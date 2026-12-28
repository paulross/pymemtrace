
.. raw:: latex

    \pagebreak

.. _tech_notes-cpymemtrace_thread_safety:

===============================================
Technical Note on ``cPyMemTrace`` Thread Safety
===============================================

:py:mod:`pymemtrace.cPyMemTrace` up to and including version 0.6
was not thread safe.

.. note::

    This chapter is something of a legacy note and describes how thread safety was achieved.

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

TODO: Clean this up and minimalise it.

---------------------------
The Solution
---------------------------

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
The linked list looks like this:

.. raw:: latex

    [Continued on the next page]

        \pagebreak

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

Note:

- The linked list is latest-first so for thread 441 ``profiler_3`` is writing to ``node[0]``,
  ``profiler_2`` is writing to ``node[4]``, ``profiler_1`` is writing to ``node[10]``
  ``profiler_0`` is writing to ``node[15]``.
  Similarly for threads 442, 443 and 444.
- Each thread is writing to the first node in the list with the corresponding thread ID.
- Each node is writing to a separate file.

-------------------------
Multithreaded Performance
-------------------------

See :ref:`tech_notes-cpymemtrace_perf_multithreaded_performance` for
a description of the performance with multiple threads.


.. rubric:: Footnotes

.. [#file_name_note] Log file names are simplified here for clarity.
