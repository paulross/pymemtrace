
.. raw:: latex

    \pagebreak

.. _tech_notes-cpymemtrace_perf:

=============================================
Technical Note on ``cPyMemTrace`` Performance
=============================================

:py:mod:`pymemtrace.cPyMemTrace` contains Python profilers and tracers written in 'C' that logs the
runtime information including the `Resident Set Size <https://en.wikipedia.org/wiki/Resident_set_size>`_
for every Python and C call and return or object allocation and de-allocation as required.

.. _tech_notes-cpymemtrace_perf_test_data:

------------------------------
Test Program and Data
------------------------------

Two tests were created:

* A 'Real World' single threaded application.
  This illustrates the advantages, and cost, of tracing.
* An artificial application that creates a large number of in-memory objects.
  This is used to evaluate the the advantages, and performance, of tracing of multithreaded applications.

Firstly the 'real world' application:

--------------------------------------
Real World Single Threaded Application
--------------------------------------

This tests the performance of ``cPyMenTrace`` with a real world program.
The program reads remote sensing structured text files containing static data and dynamic arrays of floating point data
and summarised them as HTML pages.
The input was 3 files totalling 1.3Mb.

Platform was a Mac Book Pro (late 2018) 2.7 GHz Intel Core i7 running macOS Ventura 13.5.

The command used was:

.. code-block::  shell

    time tdlastohtml example_data/LAS/data tmp/LASTOHTML_A

.. list-table:: **Single Threaded Real World Application**
   :widths: 30 15 15 15 15
   :header-rows: 1

   * - Test
     - Time (s)
     - Relative
     - Log Size
     - Log Lines
   * - Baseline
     - 0.520
     - 0x
     - 0
     - 0
   * - Profile ``d_rss_trigger=-1``
     - 5.64
     - 10.8x
     - 56K
     - 268
   * - Profile ``d_rss_trigger=0``
     - 21.9
     - 42.2x
     - 952M
     - 4.4M
   * - Trace ``d_rss_trigger=-1``
     - 7.21
     - 13.9x
     - 54K
     - 256
   * - Trace ``d_rss_trigger=0``
     - 31.2
     - 60x
     - 1.5G
     - 7M
   * - Ref. Trace ``include_builtins=False``
     - 6.86
     - 13.2x
     - 202M
     - 708K
   * - Ref. Trace ``include_builtins=True``
     - 34.6
     - 66.6x
     - 1.2G
     - 4M
   * - Ref. Trace ``include_builtins=False, include_tp_names=['LASSection,]``
     - 0.714
     - 1.37x
     - 7K
     - 29
   * - Ref. Trace ``include_builtins=False, include_tp_names=['LASSection,], gc_collect_on_exit=-1``
     - 0.731
     - 1.41x
     - 6K
     - 25

.. list-table:: **Single Threaded Real World Application**
   :widths: 30 15 15 15 15
   :header-rows: 1

   * - Test
     - Time (s)
     - Relative
     - Log Size
     - Log Lines
   * - Baseline
     - 0.520
     - 0x
     - 0
     - 0
   * - Profile ``d_rss_trigger=-1``
     - 5.64
     - 10.8x
     - 56K
     - 268
   * - Profile ``d_rss_trigger=0``
     - 21.9
     - 42.2x
     - 952M
     - 4.4M

.. list-table:: **Single Threaded Real World Application**
   :widths: 30 15 15 15 15
   :header-rows: 1

   * - Test
     - Time (s)
     - Relative
     - Log Size
     - Log Lines
   * - Baseline
     - 0.520
     - 0x
     - 0
     - 0
   * - Trace ``d_rss_trigger=-1``
     - 7.21
     - 13.9x
     - 54K
     - 256
   * - Trace ``d_rss_trigger=0``
     - 31.2
     - 60x
     - 1.5G
     - 7M


.. list-table:: **Single Threaded Real World Application**
   :widths: 50 15 15 15 15
   :header-rows: 1

   * - Test
     - Time (s)
     - Relative
     - Log Size
     - Log Lines
   * - Baseline
     - 0.520
     - 0x
     - 0
     - 0
   * - Ref. Trace, default
     - 6.86
     - 13.2x
     - 202M
     - 708K
   * - ``include_builtins=True``
     - 34.6
     - 66.6x
     - 1.2G
     - 4M
   * - ``include_tp_names=['LASSection,]``
     - 0.714
     - 1.37x
     - 7K
     - 29
   * - ``include_tp_names=['LASSection,], gc_collect_on_exit=-1``
     - 0.731
     - 1.41x
     - 6K
     - 25


.. _tech_notes-cpymemtrace_perf_profiling:

Profiling
---------------------------------------

The :py:class:`pymemtrace.cPyMemTrace.Profile` class that logs Python and C code.
This ignores Python line, opcode and exception events.
``pymemtrace`` provides a decorator :py:func:`pymemtrace.cpymemtrace_decs.profile` that will profile a function.
For example:

.. code-block::  python

    from pymemtrace import cpymemtrace_decs

    @cpymemtrace_decs.profile(
        message="LASToHTML Profile d_rss_trigger=0",
        d_rss_trigger=0,
    )
    def process_arguments(args, log_level):
        # Execution code here.
        pass

In this exercise there were 4.4m profiling events.
When ``d_rss_trigger=-1`` then only events that change the RSS by >= the page size (4096 bytes) are reported.
When ``d_rss_trigger=0`` then all events are reported.

.. _tech_notes-cpymemtrace_perf_profiling_performance:

Profiling Performance
^^^^^^^^^^^^^^^^^^^^^

Here is the cost of profiling given various options:

.. list-table:: **cPyMemTrace Profiling Performance**
   :widths: 30 15 15 15 15 50
   :header-rows: 1

   * - Setup
     - Time (s)
     - Time Rel.
     - Log Size
     - Log Lines
     - Notes
   * - No Profiling
     - 0.765
     - 1x
     - 0
     - 0
     - Baseline execution.
   * - Profile
     - 6.81
     - 8.9x
     - 399K
     - 2,095
     - ``d_rss_trigger=-1``
   * - Profile, all events
     - 32.4
     - 42x
     - 831M
     - 4,428,053
     - ``d_rss_trigger=0``

As expected reporting every event is about four times as expensive (in time) compared to those events
that trigger large changes in the RSS.

.. _tech_notes-cpymemtrace_perf_tracing:

Tracing
--------

The :py:class:`pymemtrace.cPyMemTrace.Trace` class that logs pure Python code,
it ignores C call, and return events.
``pymemtrace`` provides a decorator :py:func:`pymemtrace.cpymemtrace_decs.trace` that will profile a function.
For example:

.. code-block::  python

    from pymemtrace import cpymemtrace_decs

    @cpymemtrace_decs.trace(
        message="LASToHTML Trace d_rss_trigger=0",
        d_rss_trigger=0,
    )
    def process_arguments(args, log_level):
        # Execution code here.
        pass

In this exercise there were 7m profiling events.
When ``d_rss_trigger=-1`` then only events that change the RSS by >= the page size (4096 bytes) are reported.
When ``d_rss_trigger=0`` then all events are reported.


.. _tech_notes-cpymemtrace_perf_tracing_performance:

Tracing Performance
^^^^^^^^^^^^^^^^^^^

Here is the cost of tracing given various options:

.. list-table:: **cPyMemTrace Tracing Performance**
   :widths: 30 15 15 15 15 50
   :header-rows: 1

   * - Setup
     - Time (s)
     - Time Rel.
     - Log Size
     - Log Lines
     - Notes
   * - No Tracing
     - 0.765
     - 1x
     - 0
     - 0
     - Baseline execution.
   * - Trace
     - 13.0
     - 17x
     - 443K
     - 2,326
     - ``d_rss_trigger=-1``
   * - Trace, all
     - 47.6
     - 62x
     - 1.3G
     - 7,044,826
     - ``d_rss_trigger=0``

This is similar to Profiling but the event count is much larger and that shows up in the runtime cost.

.. _tech_notes-cpymemtrace_perf_reference_tracing:

Reference Tracing
-----------------

The :py:class:`pymemtrace.cPyMemTrace.ReferenceTracing` class that logs every allocation and de-allocation.
The log file format is different to the Profile/Traace file format.
See :ref:`tech_notes-cpymemtrace_log_file` for the details.
``pymemtrace`` provides a decorator :py:func:`pymemtrace.cpymemtrace_decs.reference_tracing` that will
profile a function.

Here are the code examples, firstly reference tracing all except the builtin types (``int``, ``str`` etc.).
This is the default:

.. code-block::  python

    @cpymemtrace_decs.reference_tracing(
        message="LASToHTML Reference Tracing include_builtins=False",
        include_builtins=False,
    )
    def process_arguments(args, log_level):
        # Execution code here.
        pass

Then reference tracing *including* all the Python builtins:

.. code-block::  python

    @cpymemtrace_decs.reference_tracing(
        message="LASToHTML Reference Tracing include_builtins=True",
        include_builtins=True,
    )
    def process_arguments(args, log_level):
        # Execution code here.
        pass

Now reference tracing but only reporting on a specific type and no builtin types:

.. code-block::  python

    @cpymemtrace_decs.reference_tracing(
        message=(
            "LASToHTML Reference Tracing include_builtins=False"
            " include_tp_names=['LASSection',]"
        ),
        include_builtins=False,
        include_tp_names=['LASSection',],
    )
    def process_arguments(args, log_level):
        # Execution code here.
        pass

Now reference tracing but only reporting on a specific type and no builtin types with no garbage collection run:

.. code-block::  python

    @cpymemtrace_decs.reference_tracing(
        message=(
            "LASToHTML Reference Tracing include_builtins=False"
            " include_tp_names=['LASSection',]"
        ),
        include_builtins=False,
        include_tp_names=['LASSection',],
        gc_collect_on_exit=-1,
    )
    def process_arguments(args, log_level):
        # Execution code here.
        pass

Finally reference tracing but only reporting on a specific type and no builtin types but with a
full Garbage Collection run before closing the log file:

.. code-block::  python

    @cpymemtrace_decs.reference_tracing(
        message=(
            "LASToHTML Reference Tracing include_builtins=False"
            " include_tp_names=['LASSection',]"
            " gc_collect_on_exit=2"
        ),
        include_builtins=False,
        include_tp_names=['LASSection',],
        gc_collect_on_exit=2, # The default.
    )
    def process_arguments(args, log_level):
        # Execution code here.
        pass

.. _tech_notes-cpymemtrace_perf_reference_tracing_performance:

Reference Tracing Performance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Here are the results compared to the baseline of no tracing:

.. list-table:: **cPyMemTrace Reference Tracing Performance**
   :widths: 30 15 15 15 15 50
   :header-rows: 1

   * - Setup
     - Time (s)
     - Time Rel.
     - Log Size
     - Log Lines
     - Notes
   * - No Tracing
     - 1.5
     - 1x
     - 0
     - 0
     - Baseline execution.
   * - Ref Trace, no builtins
     - 4.79
     - 3.2x
     - 188M
     - 711k
     - ``include_builtins=False``
   * - Ref Trace, with builtins
     - 22.03
     - 14.7x
     - 1.1G
     - 4.2M
     - ``include_builtins=True``
   * - Ref Trace, single class
     - 2.07
     - 1.38x
     - 3.6K
     - 16
     - ``include_tp_names=['LASSection',]`` ``gc_collect_on_exit=-1``
   * - Ref Trace, single class, with GC
     - 1.73
     - 1.15x
     - 6.8K
     - 28
     - ``include_tp_names=['LASSection',]``

Reference tracing can be quite invasive as it can record *every* Python object allocation and de-allocation.
Including builtins can increse the executions time by 5x compared to ignoring builtins.

Reference tracing a single type is remarkably effective and efficient.
The Garbage Collection run adds very little to the execution time.


Reference Tracing With DEBUG Set
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In ``setup.py`` a flag, ``DEBUG`` can be set ``True`` or ``False``.
If ``True`` then ``pymemtrace`` Reference Tracing is compiled with extra integrity checks.
This looks at what those extra integrity checks cost.

.. list-table:: **cPyMemTrace Reference Tracing DEBUG Performance**
   :widths: 15 15 15 30 15 15 35
   :header-rows: 1

   * - Tracing
     - DEBUG
     - Builtins
     - Types
     - GC
     - Relative Timing
     - Notes
   * - No
     - False
     - N/A
     - N/A
     - N/A
     - 1x
     - Baseline execution.
   * - No
     - True
     - N/A
     - N/A
     - N/A
     - 1.003x
     -
   * - Yes
     - True
     - No
     - All
     - Yes
     - 1.651x
     -
   * - Yes
     - True
     - Yes
     - All
     - Yes
     - 1.125x
     -
   * - Yes
     - True
     - No
     - ``['LASSection',]``
     - Yes
     - 1.275x
     -
   * - Yes
     - True
     - No
     - ``['LASSection',]``
     - No
     - 1.414x
     -

Conclusion: the use of ``DEBUG`` has an effect on runtime but the effect is small.

.. _tech_notes-cpymemtrace_threaded_performance:

---------------------------------
A Multithreaded Application
---------------------------------

``pymemtrace`` version 0.7+ supports multithreading applications.
Some representative tests shows that the performance of the thread safe branch is within 5% to 10% of non-thread safe branch.
So the mutexes do not have any significant cost.

Test Setup
----------

This is a test of a multithreaded application with various Tracing techniques.
Th test in ``tests/test_cpymemtrace_perf.py`` creates and destroys multiple objects of ``StringAandTime`` that look
like this:

.. code-block:: python

    class StringAndTime:
        """Just a recognisable class with a datetime and a random string."""

        def __init__(self, size: int):
            self.now = datetime.datetime.now()
            self.str = ''.join(random.choices(string.printable, k=size))

This exercises multiple builtins and objects from the standard library.

The test code creates multiple values of a ``StringAndTime``, pushes them ont a list and then
pops them all off.
For example:

.. code-block:: python

    def generic_tracing_push_pop_to_list(
            thread_name: str, count: int, min_size: int, max_size: int
    ) -> None:
        """Creates a count of StringAndTime of min_size, max_size."""
        object_list = []
        for i in range(count):
            value = StringAndTime(random.randint(min_size, max_size))
            object_list.append(value)
        while object_list:
            value = object_list.pop()

The this can be invoked under the watchful eye of a Profiler/Tracer/Reference Tracer,
in this case a Profiler:

.. code-block:: python

    def profile_to_temporary_file(
            d_rss_trigger, thread_name, count, min_size, max_size
    ):
        """Tests Profiling writing creating a temporary file and a profiler and
        creating a count of StringAndTime of min_size, max_size.
        Returns the file data as a bytes object."""
        message = f'profile_to_temporary_file():'
        with tempfile.NamedTemporaryFile() as file:
            with cPyMemTrace.Profile(d_rss_trigger=d_rss_trigger) as profiler:
                generic_tracing_push_pop_to_list(
                    profiler, thread_name, count, min_size, max_size
                )
            file.flush()
            file_data = file.read()
            return file_data

This would be the *baseline* test running in the ``MainThread``.

For multiple threads the test looks like this:

.. code-block:: python

    def test_profiling_performance_multi_threaded(d_rss_trigger, num_threads):
        threads = []
        for i in range(num_threads):
            args= (d_rss_trigger, f'Thread-{chr(i + 65)}', 64, 1 << 16, 1 << 16,)
            threads.append(
                threading.Thread(target=profile_to_temporary_file, args=args,),
            ),
        time_start = time.perf_counter()
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        time_exec = time.perf_counter() - time_start
        print('Profile (multi thread):'
            f' num_threads: {num_threads:2d}'
            f' Time: {time_exec:10.6f} (s)'
        )

This test creates and destroys 64 of these objects with a ``size`` of 65536.
This is called with the pair ``(num_threads, count)`` in the sequence
``((1, 64), (2, 32), (4, 16), ..., (64, 1))`` so that the same amount of total work is done for each test.
The threads share the work so with, say 32 threads each thread creates and destroys two ``StringAndTime`` objects.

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
     - +1.5%
   * - Profile, ``d_rss_trigger=-1``
     - 16.3
     - 16.6
     - +1.5%
   * - Profile, ``d_rss_trigger=0``
     - 71.6
     - 73.4
     - +2.6%
   * - Trace, ``d_rss_trigger=-1``
     - 4.89
     - 5.22
     - +6.7%
   * - Trace, ``d_rss_trigger=0``
     - 17.1
     - 18.3
     - +6.6%
   * - RefTrace, ``include_builtins=True``
     - 62.1
     - 68.2
     - +9.8%
   * - RefTrace, ``include_builtins=False``
     - 0.74
     - 0.689
     - -6.8%
   * - RefTrace, ``include_tp_names=["StringAndTime"]``
     - 0.663
     - 0.686
     - +3.4%
   * - RefTrace, ``include_tp_names=["StringAndTime"]`` no GC
     - 0.651
     - 0.688
     - +5.7%

Conclusion: The use of locks imposes a typical cost hovering around 5%.
It would be possible to make the locks compilation specific fo using ``pymemtrace`` slightly
faster for single threaded applications, but more dangerous if used multithreaded.
The cost of locks seems acceptable.



TODO: Reorganise this.

Single Threaded Performance
--------------------------------------

.. _tech_notes-cpymemtrace_perf_singlehreaded_profiling:

Profiling
^^^^^^^^^^^^^^^^^^^^^^^

.. _tech_notes-cpymemtrace_perf_singlethreaded_tracing:

Tracing
^^^^^^^^^^^^^^^^^^^^^^^

.. _tech_notes-cpymemtrace_perf_singlethreaded_reference_tracing:

Reference Tracing
^^^^^^^^^^^^^^^^^^^^^^^

TODO: This is reference tracing, include Profile and Trace data
TODO:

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
   * - Reference Tracing, no builtins
     - 0.799
     - 1.29x
     - 117kB
     - 519
     - Default.
   * - Reference Tracing, inc. builtins
     - 69.9
     - 113x
     - 2.3GB
     - 8m
     - ``include_builtins=True``
   * - Reference Tracing, one type
     - 0.735
     - 1.19x
     - 47kB
     - 261
     - ``include_tp_names=['StringAndTime']``
   * - Reference Tracing, one type, no GC
     - 0.819
     - 1.33x
     - 47kB
     - 261
     - ``include_tp_names=['StringAndTime'], gc_collect_on_exit=-1``

Conclusions:

- Reference Tracing builtins is very expensive and the log file is huge.
- Reference Tracing ignoring builtins imposes only a small overhead.
- Reference Tracing specified types makes a small improvement in the runtime and a much more focussed log.
- Reference Tracing Using GC does not add significant cost.

Multi-Threaded Performance
------------------------------


Each tracing technique imposes a cost.
Here is a summary of those costs, with different tracing parameters compared with not tracing at all.


Multithreaded Profiling
^^^^^^^^^^^^^^^^^^^^^^^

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


Multithreaded Tracing
^^^^^^^^^^^^^^^^^^^^^^^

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


Multithreaded Reference Tracing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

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

.. list-table:: **Baseline with Threading**
   :widths: 30 15 15 15 15 15 15 15
   :header-rows: 1

   * - Threads ->
     - 1
     - 2
     - 4
     - 8
     - 16
     - 32
     - 64
   * - Difference
     - -0.86%
     - +0.92%
     - +2.2%
     - +0.64%
     - +2.7%
     - +1.5%
     - -1.2%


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
     - +1.7%
     - +5.5%
     - +8.9%
     - +18%
     - +40%
     - +76%
     - +102%
   * - ``d_rss_trigger=0``
     - -5.1%
     - -5.4%
     - -2.7%
     - +3.6%
     - +18%
     - +38%
     - +90%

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
     - -1.7%
     - +2.6%
     - +5.9%
     - +13%
     - +28%
     - +34%
     - +27%
   * - ``d_rss_trigger=0``
     - +1.8%
     - +3.5%
     - +8.4%
     - +13%
     - +26%
     - +47%
     - +67%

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
     - +0.97%
     - -3.4%
     - +1.6%
     - +8.8%
     - +23%
     - +41%
     - +84%
   * - With Builtins
     - +2.6%
     - +4%
     - +3.6%
     - +5.8%
     - +9.9%
     - +19%
     - +39%
   * - ``['StringAndTime',]``
     - +0.37%
     - +1.7%
     - +6.4%
     - +12%
     - +29%
     - +45%
     - +90%
   * - ``['StringAndTime',]``, No GC
     - -2.5%
     - +1.6%
     - +0.99%
     - +0.84%
     - +0.33%
     - +5.1%
     - +3.6%

Process finished with exit code 0

