"""
Tests the cost of cPyMemTrace.

Example output, MBP 13inch, running on battery:

/Users/engun/venvs/pymemtrace_3.13_debug_A/bin/python3.13 /Users/engun/Documents/workspace/pymemtrace/tests/test_cpymemtrace_perf.py
START
BASELINE
Baseline, no tracing: Time:   0.634546 (s) count 64 min_size 65536 max_size 65536
BASELINE - DONE
PROFILING
Profile (single thread): Time:  16.341617 (s) d_rss_trigger -1 count 64 min_size 65536 max_size 65536 File size 529,356 lines 2,896
Profile (single thread): Time:  71.550425 (s) d_rss_trigger 0 count 64 min_size 65536 max_size 65536 File size 3,255,288,466 lines 16,779,904
PROFILING - DONE
TRACING
Trace (single thread): Time:   4.892242 (s) d_rss_trigger -1 count 64 min_size 65536 max_size 65536 File size 641,096 lines 3,472
Trace (single thread): Time:  17.137513 (s) d_rss_trigger 0 count 64 min_size 65536 max_size 65536 File size 814,265,808 lines 4,197,313
TRACING - DONE
REFERENCE TRACING
RefTrace: Time:  62.131349 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 2,064,368,083 lines 8,391,832
RefTrace: Time:   0.740032 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 105,085 lines 519
RefTrace: Time:   0.662996 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 41,617 lines 261
RefTrace: Time:   0.650946 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 count 64 min_size 65536 max_size 65536 File size 41,617 lines 261
REFERENCE TRACING - DONE
FINISH

Process finished with exit code 0

"""
import datetime
import faulthandler
import math
import pprint
import random
import string
import sys
import tempfile
import time
import typing

import pytest

from pymemtrace import cPyMemTrace

faulthandler.enable()

DEFAULT_ARGUMENT = None
TEST_OBJECT_COUNT = 64
# (1, 2, 4, 8, 16, 32, 64)
TEST_BINARY_RANGE = tuple(1 << i for i in range(1 + int(math.log2(TEST_OBJECT_COUNT))))
TEST_OBJECT_MIN_SIZE = 1 << 16
TEST_OBJECT_MAX_SIZE = 1 << 16

# Set True to dump internal data structures.
DUMP = True

# Test specifications used by pytest and __main__.

# Baseline performance, single threaded, no  tracing.
TEST_NO_TRACING_BASELINE_PERFORMANCE_SINGLE_THREADED_ARGS = [
    (
        # Test parameters
        TEST_OBJECT_COUNT, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ),
]

# Profiling with cPyMemTrace.Profile
TEST_PROFILING_PERFORMANCE_SINGLE_THREADED_ARGS = [
    (
        # Profiler parameters
        -1,  # Default
        # Test parameters
        TEST_OBJECT_COUNT, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ),
    (
        # Profiler parameters
        0,
        # Test parameters
        TEST_OBJECT_COUNT, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ),
]


# Parameters for Tracing. These are dupes of Profiling parameters.
TEST_TRACING_PERFORMANCE_SINGLE_THREADED_ARGS = TEST_PROFILING_PERFORMANCE_SINGLE_THREADED_ARGS

# Reference Tracing with cPyMemTrace.ReferenceTracing
# Single threaded performance with a reference tracing profiler
TEST_REFERENCE_TRACING_PERFORMANCE_SINGLE_THREADED_ARGS = [
    # Include builtins.
    (
        # Profiler parameters
        True, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT,
        # Test parameters
        TEST_OBJECT_COUNT, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ),
    # Exclude builtins.
    (
        # Profiler parameters
        False, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT,
        # Test parameters
        TEST_OBJECT_COUNT, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ),
    # Exclude builtins, specific type list, with GC.
    (
        # Profiler parameters
        False, DEFAULT_ARGUMENT, ['StringAndTime', ], DEFAULT_ARGUMENT,
        # Test parameters
        TEST_OBJECT_COUNT, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ),
    # Exclude builtins, specific type list, without GC.
    (
        # Profiler parameters
        False, DEFAULT_ARGUMENT, ['StringAndTime', ], -1,
        # Test parameters
        TEST_OBJECT_COUNT, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ),
]


class StringAndTime:
    """Just a recognisable class with a datetime and a random string."""

    def __init__(self, size: int):
        self.now = datetime.datetime.now()
        self.str = ''.join(random.choices(string.printable, k=size))


if sys.version_info.minor >= 13:
    GENERIC_TRACING_PROFILER_ARG_TYPE = typing.Optional[
        typing.Union[
            cPyMemTrace.Profile,
            cPyMemTrace.Trace,
            cPyMemTrace.ReferenceTracing,
        ]
    ]
else:
    GENERIC_TRACING_PROFILER_ARG_TYPE = typing.Optional[
        typing.Union[
            cPyMemTrace.Profile,
            cPyMemTrace.Trace,
        ]
    ]


def generic_tracing_push_pop_to_list(
        profiler: GENERIC_TRACING_PROFILER_ARG_TYPE,
        thread_name: str, count: int, min_size: int, max_size: int
) -> None:
    """Creates a count of StringAndTime of min_size, max_size.
    Optionally  under the watchful gaze of one of the tracers."""
    object_list = []
    for i in range(count):
        value = StringAndTime(random.randint(min_size, max_size))
        if profiler is not None:
            profiler.write_message_to_log(f'added item {i} at 0x{id(value):x} from thread {thread_name}')
        object_list.append(value)
    idx = len(object_list) - 1

    if profiler is not None:
        if DUMP:
            if type(profiler) == cPyMemTrace.ReferenceTracing:
                print(f' reference_tracing_live_object_counts({thread_name}) '.center(75, '-'))
                pprint.pprint(cPyMemTrace.reference_tracing_live_object_counts())
                print(f' reference_tracing_live_object_counts({thread_name}) DONE '.center(75, '-'))

    while object_list:
        value = object_list.pop()
        if profiler is not None:
            profiler.write_message_to_log(f'removed item {idx} at 0x{id(value):x} from thread {thread_name}')
        idx -= 1


# These are not that slow. Typically, 0.5s each.
# @pytest.mark.slow
@pytest.mark.parametrize(
    # Test parameters
    'count, min_size, max_size',
    TEST_NO_TRACING_BASELINE_PERFORMANCE_SINGLE_THREADED_ARGS
)
def test_no_tracing_baseline_performance_single_threaded(
        count, min_size, max_size
):
    """Tests baseline with no Tracing."""
    time_start = time.perf_counter()
    generic_tracing_push_pop_to_list(None, 'Main Thread', count, min_size, max_size)
    time_exec = time.perf_counter() - time_start
    print(
        f'Baseline, no tracing:'
        f' Time: {time_exec:10.6f} (s)'
        f' count {count}'
        f' min_size {min_size}'
        f' max_size {max_size}'
    )


# Profiling with cPyMemTrace.Profile
def profile_to_temporary_file(
        d_rss_trigger,
        thread_name, count, min_size, max_size
):
    """Tests Profiling writing creating a temporary file and a profiler and
    creating a count of StringAndTime of min_size, max_size.
    Returns the file data as a bytes object."""
    message = f'reference_tracing_to_temporary_file():'
    with tempfile.NamedTemporaryFile() as file:
        kwargs = {
            'message': message,
            'filepath': file.name,
        }
        # Non-None used profiler defaults.
        if d_rss_trigger is not DEFAULT_ARGUMENT:
            kwargs['d_rss_trigger'] = d_rss_trigger
        with cPyMemTrace.Profile(**kwargs) as profiler:
            assert profiler.log_file_path() == file.name
            generic_tracing_push_pop_to_list(profiler, thread_name, count, min_size, max_size)
        file.flush()
        file_data = file.read()
        return file_data


@pytest.mark.slow
@pytest.mark.parametrize(
    # Profiler parameters
    'd_rss_trigger'
    # Test parameters
    ', count, min_size, max_size',
    TEST_PROFILING_PERFORMANCE_SINGLE_THREADED_ARGS
)
def test_profiling_performance_single_threaded(
        d_rss_trigger, count, min_size, max_size
):
    """Tests Profiling writing to a temporary file."""
    time_start = time.perf_counter()
    file_data = profile_to_temporary_file(
        d_rss_trigger,
        'Main Thread', count, min_size, max_size
    )
    time_exec = time.perf_counter() - time_start
    file_lines = file_data.split(b"\n")
    print(
        'Profile (single thread):'
        f' Time: {time_exec:10.6f} (s)'
        f' d_rss_trigger {d_rss_trigger:d}'
        f' count {count}'
        f' min_size {min_size}'
        f' max_size {max_size}'
        f' File size {len(file_data):,d}'
        f' lines {len(file_lines):,d}'
    )


# Tracing with cPyMemTrace.Trace
def trace_to_temporary_file(
        d_rss_trigger,
        thread_name, count, min_size, max_size
):
    """Tests Tracing writing creating a temporary file and a profiler and
    creating a count of StringAndTime of min_size, max_size.
    Returns the file data as a bytes object."""
    message = f'trace_tracing_to_temporary_file():'
    with tempfile.NamedTemporaryFile() as file:
        kwargs = {
            'message': message,
            'filepath': file.name,
        }
        # Non-None used profiler defaults.
        if d_rss_trigger is not DEFAULT_ARGUMENT:
            kwargs['d_rss_trigger'] = d_rss_trigger
        with cPyMemTrace.Trace(**kwargs) as profiler:
            assert profiler.log_file_path() == file.name
            generic_tracing_push_pop_to_list(profiler, thread_name, count, min_size, max_size)
        file.flush()
        file_data = file.read()
        return file_data


@pytest.mark.slow
@pytest.mark.parametrize(
    # Profiler parameters
    'd_rss_trigger'
    # Test parameters
    ', count, min_size, max_size',
    TEST_TRACING_PERFORMANCE_SINGLE_THREADED_ARGS
)
def test_tracing_performance_single_threaded(
        d_rss_trigger, count, min_size, max_size
):
    """Tests Tracing writing to a temporary file."""
    time_start = time.perf_counter()
    file_data = trace_to_temporary_file(
        d_rss_trigger,
        'Main Thread', count, min_size, max_size
    )
    time_exec = time.perf_counter() - time_start
    file_lines = file_data.split(b"\n")
    print(
        'Trace (single thread):'
        f' Time: {time_exec:10.6f} (s)'
        f' d_rss_trigger {d_rss_trigger:d}'
        f' count {count}'
        f' min_size {min_size}'
        f' max_size {max_size}'
        f' File size {len(file_data):,d}'
        f' lines {len(file_lines):,d}'
    )


# Reference Tracing
def reference_tracing_to_temporary_file(
        include_builtins, exclude_tp_names, include_tp_names, gc_collect_on_exit,
        thread_name, count, min_size, max_size
):
    """Tests Reference Tracing writing creating a temporary file and a profiler and
    creating a count of StringAndTime of min_size, max_size.
    Returns the file data as a bytes object."""
    message = f'reference_tracing_to_temporary_file():'
    with tempfile.NamedTemporaryFile() as file:
        kwargs = {
            'message': message,
            'filepath': file.name,
            'include_builtins': include_builtins,
        }
        # Non-None used profiler defaults.
        if exclude_tp_names is not DEFAULT_ARGUMENT:
            kwargs['exclude_tp_names'] = exclude_tp_names
        if include_tp_names is not DEFAULT_ARGUMENT:
            kwargs['include_tp_names'] = include_tp_names
        if gc_collect_on_exit is not DEFAULT_ARGUMENT:
            kwargs['gc_collect_on_exit'] = gc_collect_on_exit
        with cPyMemTrace.ReferenceTracing(**kwargs) as profiler:
            assert profiler.log_file_path() == file.name
            print(f'TRACE: {type(profiler)}')
            generic_tracing_push_pop_to_list(profiler, thread_name, count, min_size, max_size)
        file.flush()
        file_data = file.read()
        return file_data


@pytest.mark.slow
@pytest.mark.skipif(not (sys.version_info.minor >= 13), reason='Python >= 3.13')
@pytest.mark.parametrize(
    # Profiler parameters
    'include_builtins, exclude_tp_names, include_tp_names, gc_collect_on_exit'
    # Test parameters
    ', count, min_size, max_size',
    TEST_REFERENCE_TRACING_PERFORMANCE_SINGLE_THREADED_ARGS
)
def test_reference_tracing_performance_single_threaded(
        include_builtins, exclude_tp_names, include_tp_names, gc_collect_on_exit,
        count, min_size, max_size
):
    """Tests Reference Tracing writing to a temporary file."""
    time_start = time.perf_counter()
    file_data = reference_tracing_to_temporary_file(
        include_builtins, exclude_tp_names, include_tp_names, gc_collect_on_exit,
        'Main Thread', count, min_size, max_size
    )
    time_exec = time.perf_counter() - time_start
    file_lines = file_data.split(b"\n")
    print(
        'RefTrace:'
        f' Time: {time_exec:10.6f} (s)'
        f' include_builtins {include_builtins:d}'
        f' exclude_tp_names {exclude_tp_names}'
        f' include_tp_names {include_tp_names}'
        f' gc_collect_on_exit {gc_collect_on_exit}'
        f' count {count}'
        f' min_size {min_size}'
        f' max_size {max_size}'
        f' File size {len(file_data):,d}'
        f' lines {len(file_lines):,d}'
    )


def main():
    print('START')

    # print('BASELINE')
    # # Baseline performance, single threaded, no reference tracing.
    # for args in TEST_NO_TRACING_BASELINE_PERFORMANCE_SINGLE_THREADED_ARGS:
    #     test_no_tracing_baseline_performance_single_threaded(*args)
    # print('BASELINE - DONE')
    #
    # print('PROFILING')
    # # Single threaded performance with a profiler
    # for args in TEST_PROFILING_PERFORMANCE_SINGLE_THREADED_ARGS:
    #     test_profiling_performance_single_threaded(*args)
    # print('PROFILING - DONE')
    #
    # print('TRACING')
    # # Single threaded performance with a tracer
    # for args in TEST_TRACING_PERFORMANCE_SINGLE_THREADED_ARGS:
    #     test_tracing_performance_single_threaded(*args)
    # print('TRACING - DONE')

    print('REFERENCE TRACING')
    # Single threaded performance with a reference tracer
    for args in TEST_REFERENCE_TRACING_PERFORMANCE_SINGLE_THREADED_ARGS:
        test_reference_tracing_performance_single_threaded(*args)
    print('REFERENCE TRACING - DONE')

    print('FINISH')
    return 0


if __name__ == '__main__':
    exit(main())
