
A scratch file for checking restructured text constructs.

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

This is very invasive if every C function call and return is required.
See :ref:`tech_notes-cpymemtrace_perf_single_threaded_profiling_performance` for a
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
See :ref:`tech_notes-cpymemtrace_perf_single_threaded_tracing_performance` for a
comparison with a "real world" application.


TODO:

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

.. list-table:: **Profiling with Threading**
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

.. list-table:: **Tracing with Threading**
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

.. list-table:: **Reference Tracing with Threading**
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
