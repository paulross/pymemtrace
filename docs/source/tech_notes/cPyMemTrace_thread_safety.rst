
.. raw:: latex

    \pagebreak

.. _tech_notes-cpymemtrace_thread_safety:


===============================================
Technical Note on ``cPyMemTrace`` Thread Safety
===============================================

:py:mod:`pymemtrace.cPyMemTrace` up to and including version 0.6
was not thread safe.

-------------------------------
The Problem
-------------------------------

The CPython runtime can only have one Profile/Trace/Reference Trace
callback function at any time.
:py:mod:`pymemtrace.cPyMemTrace` gets over this limitation where multiple
tracers are required by maintaining a linked list of callbacks.
When a new one is created it is pushed onto the head of the list and
takes precedence.
When it goes out of scope it is popped from the list and the older one
is re-registered.

For example:

.. code-block:: python

    from pymemtrace import cPyMemTrace

    with cPyMemTrace.ReferenceTracing(filepath='A.log'):
        # Now writing to "A.log"
        with cPyMemTrace.ReferenceTracing(filepath='B.log'):
            # Writing to "A.log" is suspended.
            # Now writing to "B.log"
            pass
        # The log file "B.log" is closed.
        # Writing to "A.log" is resumed.
        pass
    # The log file "A.log" is closed.

This works fine for a single threaded process.
However with multiple threads this fails.

Introducing Threading
---------------------

Supposing that we have this code:

.. code-block:: python

    import threading

    from pymemtrace import cPyMemTrace

    def do_work(some_argument):
        with cPyMemTrace.ReferenceTracing() as profiler:
            profiler.write_message_to_log(f'Starting: {some_argument}')
            # Do some work...

    threads = [
        threading.Thread(target=do_work, args=('Thread-A',),),
        threading.Thread(target=do_work, args=('Thread-B',),),
    ]
    # Start each thread
    for t in threads:
        t.start()
    # Wait for all threads to finish
    for t in threads:
        t.join()

Thread A will create a log file, say "A.log" [#file_name_note]_.
The linked list of Reference Tracers will look like this:


.. code-block:: text

    Head Node
        |
    File "A.log" ---> NULL

Then thread B creates a log file, say "B.log"
The linked list of Reference Tracers now looks like this:

.. code-block:: text

    Head Node
        |
    File "B.log" ---> File "A.log" ---> NULL

Now both threads are writing events to "B.log".
Suppose thread A completes first it will pop off the head node
closing the file "B.log".
Then the linked list will look like this:

.. code-block:: text

    Head Node
        |
    File "A.log" ---> NULL

And, as thread B is still running, it is writing events to the file
meant for thread A.

So both log files are corrupt, "B.log" has events from thread A
and thread B and "A.log" contains events from thread A and
trailing events from thread B.

Compelling a Common Log File
----------------------------

One solution might be that all treads write to a common, named, log file
like this:

.. code-block:: python

    import threading

    from pymemtrace import cPyMemTrace

    def do_work(some_argument):
        with cPyMemTrace.ReferenceTracing(filepath='do_work.log') as profiler:
            profiler.write_message_to_log(f'Starting: {some_argument}')
            # Do some work...

    threads = [
        threading.Thread(target=do_work, args=('Thread-A',),),
        threading.Thread(target=do_work, args=('Thread-B',),),
    ]
    # Start each thread
    for t in threads:
        t.start()
    # Wait for all threads to finish
    for t in threads:
        t.join()

Now both threads will have a separate ``FILE *`` to the same output stream
but those ``FILE *`` handles can be in a different state.
In particular the write pointer (found by ``tell()``) can be different.
Both ``FILE *`` handles will have a write pointer less than or equal
to the file length so there is no chance of writing beyond that.
However each thread can overwrite the others output.

---------------------------
The Solution
---------------------------

Macros
------

Include threading:

.. code-block:: c

    #ifdef WITH_THREAD
    #include "pythread.h"
    #endif

Conditional compilation:

.. code-block:: c

    /* Allow setup.py to override this with extra_compile_args */
    #ifndef PYMEMTRACE_THREAD_SUPPORT_PROFILE_TRACE
    /* Default in this code. */
    #define PYMEMTRACE_THREAD_SUPPORT_PROFILE_TRACE 1

    /* And... */
    #ifndef PYMEMTRACE_THREAD_SUPPORT_REFERENCE_TRACE
    #define PYMEMTRACE_THREAD_SUPPORT_REFERENCE_TRACE 1

    /* Verbose output as the data structures change etc. */
    #ifndef PYMEMTRACE_THREAD_SUPPORT_DEBUG
    #define PYMEMTRACE_THREAD_SUPPORT_DEBUG 1


Locks
-----

Prior to Python 3.13 we had this, assuming that the obj had a ``lock``:

.. code-block:: c

    typedef struct {
        PyObject_HEAD
    #ifdef WITH_THREAD
        PyThread_type_lock lock;
    #endif
    } SomeObject;

These were the macros used in acquiring and releasing the lock:

.. code-block:: c

    #define ACQUIRE_LOCK(obj) do {                      \
        if (!PyThread_acquire_lock((obj)->lock, 0)) {   \
            Py_BEGIN_ALLOW_THREADS                      \
            PyThread_acquire_lock((obj)->lock, 1);      \
            Py_END_ALLOW_THREADS                        \
        } } while (0)

    #define RELEASE_LOCK(obj) PyThread_release_lock((obj)->lock)


From Python 3.13 we have ``PyMutex``:
https://docs.python.org/3/c-api/synchronization.html#synchronization-primitives
That is used like this:

.. code-block:: c

    typedef struct {
        PyObject_HEAD
    #ifdef WITH_THREAD
        PyMutex mutex;
    #endif
    } SomeObject;

.. code-block:: c

    PyMutex_Lock(obj->mutex);
    /* Do stuff. */
    PyMutex_Unlock(obj->mutex);

Perhaps choose between the field name "lock" or "mutex".

So a Python version dependent code might look like this:

.. code-block:: c

    #if PY_MAJOR_VERSION != 3
        #error "Python major version must be 3"
    #endif

    #ifdef WITH_THREAD
        #if PY_MAJOR_VERSION == 3 && PY_MINOR_VERSION < 13

            #define DECLARE_LOCK_IN_PYOBJECT PyThread_type_lock _mutex_lock;

            #define ACQUIRE_LOCK(obj) do {                              \
                if (!PyThread_acquire_lock((obj)->_mutex_lock, 0)) {    \
                    Py_BEGIN_ALLOW_THREADS                              \
                    PyThread_acquire_lock((obj)->_mutex_lock, 1);       \
                    Py_END_ALLOW_THREADS                                \
                } } while (0)

            #define RELEASE_LOCK(obj) PyThread_release_lock((obj)->_mutex_lock)
        #else
            #define DECLARE_LOCK_IN_PYOBJECT PyMutex _mutex_lock
            #define ACQUIRE_LOCK(obj) PyMutex_Lock(obj->_mutex_lock)
            #define RELEASE_LOCK(obj) PyMutex_Unlock((obj)->_mutex_lock)
        #endif
    #else
        /* Non-threaded Python. */
        #define DECLARE_LOCK_IN_PYOBJECT
        #define ACQUIRE_LOCK(obj)
        #define RELEASE_LOCK(obj)
    #endif

Or do we use the Critical Section API?:
https://docs.python.org/3/c-api/synchronization.html#python-critical-section-api

Thread ID
---------

- Use ``unsigned long thread_id = PyThread_get_thread_native_id();`` DONE.
- Add the thread ID to the log file name. DONE.

Linked List(s)
--------------

- Every node on the linked list has the thread ID from which it was pushed.
  This has a widespread effect on node creation, getting an appropriate node
  and node deletion.
- Each node on the linked list has a ``prev`` pointer to the previous node.
  This is a doubly linked list and it means that an individual node
  can be removed, not just the head node.
  This has a modest effect on node creation and node deletion.
- Any thread pushinging to the linked list will need to block
  (for example on ``__enter__``) then release the lock.
- Any thread pop'ing from the linked list will need to block
  (for example on ``__exit__``), then only remove
  the first node that matches that thread's ID respecting later nodes with
  the same thread ID.
  Then release the lock.

Callback Functions
------------------

- The callback function must block before accessing the linked list head.
  Other threads might push or pop on the list.
- The appropriate linked list is passed to the Profile/Trace/Reference Trace
  callback function.
  For Profile/Trace this is statically allocated.
  For Reference Trace this can be passed as the ``*data`` parameter
  or the statically allocated list.
- The callback function identifies the thread ID.
- The callback function walks the linked list to find the first node
  with the appropriate thread ID
  (there maybe later nodes with the same thread ID which represent
  earlier context managers or decorators).
  The callback function then writes to that log file and releases the lock.

Other
-----

- Add lots of asserts to ensure data integrity.

Tests
-----

- Create tests for each of the tracing techniques with Python threading.

Performance Tests
-----------------

- Single threaded application compiled with and without thread support.
  For example the TotalDepth test.
- Multi threaded artificial test with various number of threads.

.. _tech_notes-cpymemtrace_threaded_log_files:

---------------------------
Multithreaded Log Files
---------------------------

Here is and example of multiple threads logging to multiple files.
Each thread has four context managers effectively like this (in practice a recursive call is used):

.. code-block:: python

    with cPyMemTrace.Profile() as profiler_0:
        # ...
        with cPyMemTrace.Profile() as profiler_1:
            # ...
            with cPyMemTrace.Profile() as profiler_2:
                # ...
                with cPyMemTrace.Profile() as profiler_3:
                    # ...
                # ...
            # ...
        # ...

There are four independent threads using this code, threads 922441, 922442, 922443 and 922444.
The linked list looks like this.
Note:

- The linked list is latest-first so for thread 922441 ``profiler_3`` is writing to ``node[0]``,
  ``profiler_2`` is writing to ``node[4]``, ``profiler_1`` is writing to ``node[10]``
  ``profiler_0`` is writing to ``node[15]``.
- Each thread is writing to the first node in the list with the corresponding thread ID.
- Each node is writing to a separate file.

TODO: Heron...


.. code-block:: text

    ----------------- cPyMemTrace.profile_ll_dump_to_stdout() -----------------
    wrapper_ll_dump(): Thread-B.0
    [ 0] 0xcc040 -> 0xd0040 Wrapper 0xb825a10 Thread: 441 File 0x909d348 "tmpqvyl9p_p"
    [ 1] 0xd0040 -> 0xc40b0 Wrapper 0xa186e10 Thread: 443 File 0x909d2b0 "tmpvslotyan"
    [ 2] 0xc40b0 -> 0xc40a0 Wrapper 0x909c010 Thread: 444 File 0x909d218 "tmpxpj0hd8a"
    [ 3] 0xc40a0 -> 0xc4090 Wrapper 0x9095e10 Thread: 442 File 0x87438c0 "tmpughs53vo"
    [ 4] 0xc4090 -> 0xc8030 Wrapper 0x908ea10 Thread: 441 File 0x8743828 "tmpr5xtirqi"
    [ 5] 0xc8030 -> 0xd0030 Wrapper 0xa959010 Thread: 443 File 0x8743790 "tmp8nkwf_ha"
    [ 6] 0xd0030 -> 0xc4080 Wrapper 0xa188a10 Thread: 444 File 0x87436f8 "tmpq6rdub62"
    [ 7] 0xc4080 -> 0xc8020 Wrapper 0x9093c10 Thread: 442 File 0x8743660 "tmpzb1ts31_"
    [ 8] 0xc8020 -> 0xd0020 Wrapper 0xa94ae10 Thread: 444 File 0x87435c8 "tmpo4jmgf_m"
    [ 9] 0xd0020 -> 0xd0010 Wrapper 0xa17b810 Thread: 443 File 0x8743530 "tmp7h4u72ox"
    [10] 0xd0010 -> 0xc4070 Wrapper 0xa16c410 Thread: 441 File 0x8743498 "tmpza8b84x3"
    [11] 0xc4070 -> 0xc8010 Wrapper 0x9080210 Thread: 442 File 0x8743400 "tmpf404g_ft"
    [12] 0xc8010 -> 0xcc030 Wrapper 0xa947a10 Thread: 444 File 0x8743368 "tmpmr70l6lg"
    [13] 0xcc030 -> 0xcc020 Wrapper 0xb836010 Thread: 443 File 0x87432d0 "tmp09frq4sq"
    [14] 0xcc020 -> 0xc8000 Wrapper 0xb82f010 Thread: 442 File 0x8743238 "tmpsbpl8wk_"
    [15] 0xc8000 ->     0x0 Wrapper 0xa940610 Thread: 441 File 0x87431a0 "tmpvlogy6lg"
    wrapper_ll_dump(): Thread-B.0 DONE
    --------------- cPyMemTrace.profile_ll_dump_to_stdout() DONE --------------

.. raw:: latex

    [Continued on the next page]

    \begin{landscape}

.. code-block:: text

    ----------------- cPyMemTrace.profile_ll_dump_to_stdout() -----------------
    wrapper_ll_dump(): Thread-B.0
    [ 0] @ 0x6000012cc040 Next: 0x6000012d0040 file_wrapper @ 0x7f9cdb825a10 Thread: 922441 Log file @ 0x7f9cd909d348 "tmpqvyl9p_p"
    [ 1] @ 0x6000012d0040 Next: 0x6000012c40b0 file_wrapper @ 0x7f9cda186e10 Thread: 922443 Log file @ 0x7f9cd909d2b0 "tmpvslotyan"
    [ 2] @ 0x6000012c40b0 Next: 0x6000012c40a0 file_wrapper @ 0x7f9cd909c010 Thread: 922444 Log file @ 0x7f9cd909d218 "tmpxpj0hd8a"
    [ 3] @ 0x6000012c40a0 Next: 0x6000012c4090 file_wrapper @ 0x7f9cd9095e10 Thread: 922442 Log file @ 0x7ff8587438c0 "tmpughs53vo"
    [ 4] @ 0x6000012c4090 Next: 0x6000012c8030 file_wrapper @ 0x7f9cd908ea10 Thread: 922441 Log file @ 0x7ff858743828 "tmpr5xtirqi"
    [ 5] @ 0x6000012c8030 Next: 0x6000012d0030 file_wrapper @ 0x7f9cda959010 Thread: 922443 Log file @ 0x7ff858743790 "tmp8nkwf_ha"
    [ 6] @ 0x6000012d0030 Next: 0x6000012c4080 file_wrapper @ 0x7f9cda188a10 Thread: 922444 Log file @ 0x7ff8587436f8 "tmpq6rdub62"
    [ 7] @ 0x6000012c4080 Next: 0x6000012c8020 file_wrapper @ 0x7f9cd9093c10 Thread: 922442 Log file @ 0x7ff858743660 "tmpzb1ts31_"
    [ 8] @ 0x6000012c8020 Next: 0x6000012d0020 file_wrapper @ 0x7f9cda94ae10 Thread: 922444 Log file @ 0x7ff8587435c8 "tmpo4jmgf_m"
    [ 9] @ 0x6000012d0020 Next: 0x6000012d0010 file_wrapper @ 0x7f9cda17b810 Thread: 922443 Log file @ 0x7ff858743530 "tmp7h4u72ox"
    [10] @ 0x6000012d0010 Next: 0x6000012c4070 file_wrapper @ 0x7f9cda16c410 Thread: 922441 Log file @ 0x7ff858743498 "tmpza8b84x3"
    [11] @ 0x6000012c4070 Next: 0x6000012c8010 file_wrapper @ 0x7f9cd9080210 Thread: 922442 Log file @ 0x7ff858743400 "tmpf404g_ft"
    [12] @ 0x6000012c8010 Next: 0x6000012cc030 file_wrapper @ 0x7f9cda947a10 Thread: 922444 Log file @ 0x7ff858743368 "tmpmr70l6lg"
    [13] @ 0x6000012cc030 Next: 0x6000012cc020 file_wrapper @ 0x7f9cdb836010 Thread: 922443 Log file @ 0x7ff8587432d0 "tmp09frq4sq"
    [14] @ 0x6000012cc020 Next: 0x6000012c8000 file_wrapper @ 0x7f9cdb82f010 Thread: 922442 Log file @ 0x7ff858743238 "tmpsbpl8wk_"
    [15] @ 0x6000012c8000 Next:            0x0 file_wrapper @ 0x7f9cda940610 Thread: 922441 Log file @ 0x7ff8587431a0 "tmpvlogy6lg"
    wrapper_ll_dump(): Thread-B.0 DONE
    --------------- cPyMemTrace.profile_ll_dump_to_stdout() DONE --------------

.. raw:: latex

    \end{landscape}


TODO: Heron...

.. _tech_notes-cpymemtrace_threaded_performance:

-------------------------
Multithreaded Performance
-------------------------


The Cost of Mutex Locks
-----------------------

Every time a thread needs to write to a log file it needs to obtain a lock to protect the
relevant linked list from being edited by another thread.
Of course if your application is single threaded, or only one thread is writing Profile/Trace/Reference Tracing
data, these locks are an unneeded cost.
This looks at the performance difference between code with and without the locks for Profile/Trace/Reference Tracing
with different tracing parameters.

The table shows:

* Profiling. This logs Python and C code.
  This ignores Python line, opcode and exception events:

  * ``d_rss_trigger=-1`` which logs events only when the change in RSS exceeds a page size, usually 4096 bytes.
  * ``d_rss_trigger=0`` which logs every event.

* Tracing.
  This logs pure Python code. It ignores C call, and return events:

  * ``d_rss_trigger=-1`` which logs events only when the change in RSS exceeds a page size, usually 4096 bytes.
  * ``d_rss_trigger=0`` which logs every event.

* Reference Tracing. This logs the allocation and de-allocation of Python objects:

  * ``include_builtins=True`` which logs all objects including builtin objects such as ``int``, ``list`` and so on.
  * ``include_builtins=False`` which ignores builtin objects.
  * ``include_tp_names=["StringAndTime"]`` which only logs the creation and destruction of those types.
    This includes a Garbage Collection sweep.
  * ``include_tp_names=["StringAndTime"]`` no GC which does not include a Garbage Collection sweep.

This table shows the test, the execution time with and without locks and the percentage difference
when using locks:

.. list-table:: **Cost of Mutex Locks**
   :widths: 70 15 15 15
   :header-rows: 1

   * - Test
     - No Locks (s)
     - With Locks (s)
     - % Change
   * - Baseline, no tracing
     - 0.635
     - 0.644
     - +1.5 %
   * - Profile, ``d_rss_trigger=-1``
     - 16.3
     - 16.6
     - +1.5 %
   * - Profile, ``d_rss_trigger=0``
     - 71.6
     - 73.4
     - +2.6 %
   * - Trace, ``d_rss_trigger=-1``
     - 4.89
     - 5.22
     - +6.7 %
   * - Trace, ``d_rss_trigger=0``
     - 17.1
     - 18.3
     - +6.6 %
   * - RefTrace, ``include_builtins=True``
     - 62.1
     - 68.2
     - +9.8 %
   * - RefTrace, ``include_builtins=False``
     - 0.74
     - 0.689
     - -6.8 %
   * - RefTrace, ``include_tp_names=["StringAndTime"]``
     - 0.663
     - 0.686
     - +3.4 %
   * - RefTrace, ``include_tp_names=["StringAndTime"]`` no GC
     - 0.651
     - 0.688
     - +5.7 %

Conclusion: The use of locks imposes a typical cost hovering around 5%.
It would be possible to make the locks compilation specific fo using ``pymemtrace`` slightly
faster for single threaded applications, but more dangerous if used multithreaded.
The cost of locks seems acceptable.


Reference Tracing Threaded Performance
--------------------------------------

Reference Tracing (``pymemtrace`` version 0.7+) can cope with multithreading applications.
Some representative tests shows that the performance of the thread safe branch is within +/-10% of non-thread safe branch.
So the mutexes do not have any significant cost.

This describes a test of a multithreaded application with various Reference Tracing parameters.
Th test in ``tests/test_cpymemtrace_perf.py`` creates and destroys multiple objects of ``StringAandTime`` that look
like this:

.. code-block:: python

    class StringAndTime:
        """Just a recognisable class with a datetime and a random string."""

        def __init__(self, size: int):
            self.now = datetime.datetime.now()
            self.str = ''.join(random.choices(string.printable, k=size))

This exercises multiple builtins and objects from the standard library.

The following tests create and destroy 64 of these objects with a ``size`` of 65536.
The threads share the work so with, say 32 threads each thread creates and destroys two ``StringAndTime`` objects.

Single Threaded Performance
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Here are the results of tracing with a single thread (without using the threading library):

.. list-table:: **Ref Tracing Single Threaded Performance**
   :widths: 30 15 15 15 15 50
   :header-rows: 1

   * - Setup
     - Time (s)
     - Time Rel.
     - Log Size
     - Log Lines
     - Notes
   * - No Tracing
     - 0.618
     - 1x
     - 0
     - 0
     - Baseline execution.
   * - Tracing, no builtins
     - 0.799
     - 1.29x
     - 117kB
     - 519
     - Default.
   * - Tracing, inc. builtins
     - 69.9
     - 113x
     - 2.3GB
     - 8m
     - ``include_builtins=True``
   * - Tracing, one type
     - 0.735
     - 1.19x
     - 47kB
     - 261
     - ``include_tp_names=['StringAndTime']``
   * - Tracing, one type, no GC
     - 0.819
     - 1.33x
     - 47kB
     - 261
     - ``include_tp_names=['StringAndTime'], gc_collect_on_exit=-1``

Conclusions:

- Tracing builtins is very expensive and the log file is huge.
- Tracing ignoring builtins imposes only a small overhead.
- Tracing specified types makes a small improvement in the runtime and a much more focussed log.
- Using GC does not add significant cost.

Multi-Threaded Performance
^^^^^^^^^^^^^^^^^^^^^^^^^^^

The test for multiple threads looks like this:

.. code-block:: python

    def test_reference_tracing_baseline_performance_multi_threaded(
            num_threads, count,
    ):
        threads = []
        for i in range(num_threads):
            threads.append(
                threading.Thread(
                    target=reference_tracing_push_pop_to_list,
                    args=(
                        reference_tracer, f'Thread-{chr(i + 65)}', count,
                        TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE,
                    ),
                ),
            ),
        time_start = time.perf_counter()
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        time_exec = time.perf_counter() - time_start

This is called with the pair ``(num_threads, count)`` in the sequence
``((1, 64), (2, 32), (4, 16), ..., (64, 1))`` so that the same amount of total work is done for each test.


Each tracing technique imposes a cost.
Here is a summary of those costs, with different tracing parameters compared with not tracing at all.

Firstly using ``cPyMemTrace.Profile`` which reports total memory
usage for every function call/return for both C and Python sections.
This is more suitable for logging C code, for example Python’s C extensions.
This takes a parameter ``d_rss_trigger`` which determines how when events are logged.
The value -1 means that an event is only logged when the RSS changes by one page,
usually 4096 bytes.
A value 0 means every event is logged.

.. list-table:: **Profiling Cost**
   :widths: 60 30
   :header-rows: 1

   * - Test
     - Relative Cost
   * - ``d_rss_trigger=-1``
     - 25.6x
   * - ``d_rss_trigger=0``
     - 119x

This is very invasive as every C function call and return is reported.
See :ref:`tech_notes-cpymemtrace_perf_profiling_performance` for a
comparison with a "real world" application.


Here are the results using ``cPyMemTrace.Trace``
that reports total memory usage
for every function call/return/line for Python sections.
This is more suitable for logging pure Python code.
This takes the same parameters as ``cPyMemTrace.Profile``.

.. list-table:: **Tracing Cost**
   :widths: 60 30
   :header-rows: 1

   * - Test
     - Relative Cost
   * - ``d_rss_trigger=-1``
     - 7.63x
   * - ``d_rss_trigger=0``
     - 27.2x

This is less invasive than using ``cPyMemTrace.Profile``.
See :ref:`tech_notes-cpymemtrace_perf_tracing_performance` for a
comparison with a "real world" application.


Reference Tracing logs every allocation of an Python object.


.. list-table:: **Reference Tracing Cost**
   :widths: 60 30
   :header-rows: 1

   * - Test
     - Relative Cost
   * - No Builtins
     - 1.23x
   * - With Builtins
     - 96.5x
   * - ``['StringAndTime',]``
     - 1.17x
   * - ``['StringAndTime',]``, No GC
     - 1.18x

TODO:


.. list-table:: **Baseline with Threading**
   :widths: 50 15 15 15 15 15 15 15
   :header-rows: 1

   * - Threads ->
     - 1
     - 2
     - 4
     - 8
     - 16
     - 32
     - 64
   * - Ratio, no threading
     - 0.991x
     - 1.01x
     - 1.02x
     - 1.01x
     - 1.03x
     - 1.02x
     - 0.988x

TODO:


.. list-table:: **Profiling with Threading**
   :widths: 50 15 15 15 15 15 15 15
   :header-rows: 1

   * - Threads ->
     - 1
     - 2
     - 4
     - 8
     - 16
     - 32
     - 64
   * - ``d_rss_trigger=-1``
     - 1.02x
     - 1.06x
     - 1.09x
     - 1.18x
     - 1.4x
     - 1.76x
     - 2x
   * - ``d_rss_trigger=0``
     - 0.949x
     - 0.946x
     - 0.973x
     - 1.04x
     - 1.18x
     - 1.38x
     - 1.9x

TODO:


.. list-table:: **Tracing with Threading**
   :widths: 50 15 15 15 15 15 15 15
   :header-rows: 1

   * - Threads ->
     - 1
     - 2
     - 4
     - 8
     - 16
     - 32
     - 64
   * - ``d_rss_trigger=-1``
     - 0.983x
     - 1.03x
     - 1.06x
     - 1.13x
     - 1.28x
     - 1.34x
     - 1.27x
   * - ``d_rss_trigger=0``
     - 1.02x
     - 1.04x
     - 1.08x
     - 1.13x
     - 1.26x
     - 1.47x
     - 1.67x

TODO:


.. list-table:: **Reference Tracing with Threading**
   :widths: 50 15 15 15 15 15 15 15
   :header-rows: 1

   * - Threads ->
     - 1
     - 2
     - 4
     - 8
     - 16
     - 32
     - 64
   * - No Builtins
     - 1.01x
     - 0.966x
     - 1.02x
     - 1.09x
     - 1.23x
     - 1.41x
     - 1.84x
   * - With Builtins
     - 1.03x
     - 1.04x
     - 1.04x
     - 1.06x
     - 1.1x
     - 1.19x
     - 1.39x
   * - ``['StringAndTime',]``
     - 1x
     - 1.02x
     - 1.06x
     - 1.12x
     - 1.29x
     - 1.45x
     - 1.9x
   * - ``['StringAndTime',]``, No GC
     - 0.975x
     - 1.02x
     - 1.01x
     - 1.01x
     - 1x
     - 1.05x
     - 1.04x

Process finished with exit code 0


.. rubric:: Footnotes

.. [#file_name_note] Log file names are simplified here for clarity.
