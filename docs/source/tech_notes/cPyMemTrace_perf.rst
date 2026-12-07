
.. _tech_notes-cpymemtrace_perf:

Technical Note on ``cPyMemTrace`` Performance
=============================================

:py:mod:`pymemtrace.cPyMemTrace` contains Python profilers and tracers written in 'C' that logs the
runtime information including the `Resident Set Size <https://en.wikipedia.org/wiki/Resident_set_size>`_
for every Python and C call and return or object allocation and de-allocation as required.

.. _tech_notes-cpymemtrace_perf_test_data:

------------------------------
Test Program and Data
------------------------------

This tests the performance of ``cPyMenTrace`` with a real world program.
The program reads remote sensing structured text files containing static data and dynamic arrays of floating point data
and summarised them as HTML pages.
The input was 3 files totalling 1.3Mb.

Platform was a Mac Book Pro (late 2018) 2.7 GHz Intel Core i7 running macOS Ventura 13.5.

The command used was:

.. code-block::  shell

    time tdlastohtml --log-process=0.25  example_data/LAS/data tmp/LASTOHTML_A

.. _tech_notes-cpymemtrace_perf_profiling:

---------------------------------------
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
---------------------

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

--------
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
-------------------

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

-----------------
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
-----------------------------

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


.. list-table:: **Reference Tracing Comparative Threaded Performance**
   :widths: 40 10 10 10 10 10 10 10
   :header-rows: 1

   * - Threads ->
     - 1
     - 2
     - 4
     - 8
     - 16
     - 32
     - 64
   * - No Tracing
     - 1x
     - 0.97x
     - 0.96x
     - 0.93x
     - 0.96x
     - 0.93x
     - 0.94x
   * - No Builtins
     - 1.2x
     - 1.3x
     - 1.3x
     - 1.3x
     - 1.5x
     - 1.7x
     - 2.5x
   * - With Builtins
     - 130x
     - 120x
     - 120x
     - 110x
     - 120x
     - 130x
     - 160x
   * - ``['StringAndTime',]``
     - 1.2x
     - 1.3x
     - 1.3x
     - 1.5x
     - 1.5x
     - 1.9x
     - 2.4x
   * - ``['StringAndTime',]``, No GC
     - 1.2x
     - 1.2x
     - 1.2x
     - 1.2x
     - 1.4x
     - 1.2x
     - 1.2x

Conclusions:

- The number of threads does not have much effect on the performance.

Reference Tracing With DEBUG Set
--------------------------------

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
