"""Just some scratch code to generate documentation from test data."""
import pytest


def test_ref_count_threaded_performance():
    """
.. list-table:: **cPyMemTrace Reference Tracing DEBUG Performance**
   :widths: 15 15 15 25 15 15 35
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

    """
    perf_times = {
        'No Tracing': {
            1: 0.643964,
            2: 0.627538,
            4: 0.618601,
            8: 0.601059,
            16: 0.615657,
            32: 0.600739,
            64: 0.608153,
        },
        'With Builtins': {
            1: 84.884638,
            2: 76.576525,
            4: 75.450546,
            8: 73.974299,
            16: 80.241429,
            32: 85.372480,
            64: 103.246323,
        },
        'No Builtins': {
            1: 0.763933,
            2: 0.816849,
            4: 0.815601,
            8: 0.852892,
            16: 0.973693,
            32: 1.101090,
            64: 1.618883,
        },
        '``[\'StringAndTime\',]``': {
            1: 0.780893,
            2: 0.815122,
            4: 0.821312,
            8: 0.991554,
            16: 0.986413,
            32: 1.222390,
            64: 1.524893,
        },
        '``[\'StringAndTime\',]``, No GC': {
            1: 0.760490,
            2: 0.769012,
            4: 0.784072,
            8: 0.802764,
            16: 0.884612,
            32: 0.778381,
            64: 0.804376,
        },
    }
    baseline = perf_times['No Tracing'][1]  # 0.643964
    print(""".. list-table:: **Reference Tracing Comparative Threaded Performance**
   :widths: 40 10 10 10 10 10 10 10
   :header-rows: 1

   * - Threads ->
     - 1
     - 2
     - 4
     - 8
     - 16
     - 32
     - 64""")
    for row in (
            'No Tracing',
            'No Builtins',
            'With Builtins',
            '``[\'StringAndTime\',]``',
            '``[\'StringAndTime\',]``, No GC',
    ):
        print(f'   * - {row}')
        for num_threads in sorted(perf_times[row].keys()):
            print(f'     - {perf_times[row][num_threads] / baseline:.2g}x')


if __name__ == '__main__':
    test_ref_count_threaded_performance()
