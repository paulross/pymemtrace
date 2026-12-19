"""
Tests the cost of cPyMemTrace.
"""
import datetime
import faulthandler
import math
import pprint
import random
import string
import sys
import tempfile
import threading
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
DUMP = False

# Test specifications used by pytest and __main__.

# Baseline performance, single threaded, no  tracing.
TEST_NO_TRACING_BASELINE_PERFORMANCE_SINGLE_THREADED_ARGS = [
    (
        # Test parameters
        TEST_OBJECT_COUNT, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ),
]

# Baseline performance, multithreaded, no tracing.
TEST_NO_TRACING_BASELINE_PERFORMANCE_MULTI_THREADED_ARGS = [
    (
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in TEST_BINARY_RANGE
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

# Test multithreaded profiling performance
TEST_PROFILING_PERFORMANCE_MULTI_THREADED_D_RSS_DEFAULT = [
    (
        # Profiler parameters
        -1,  # Default
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in TEST_BINARY_RANGE
]

TEST_PROFILING_PERFORMANCE_MULTI_THREADED_D_RSS_ZERO = [
    (
        # Profiler parameters
        0,
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in TEST_BINARY_RANGE
]

# Parameters for Tracing. These are dupes of Profiling parameters.
TEST_TRACING_PERFORMANCE_SINGLE_THREADED_ARGS = TEST_PROFILING_PERFORMANCE_SINGLE_THREADED_ARGS
TEST_TRACING_PERFORMANCE_MULTI_THREADED_D_RSS_DEFAULT = TEST_PROFILING_PERFORMANCE_MULTI_THREADED_D_RSS_DEFAULT
TEST_TRACING_PERFORMANCE_MULTI_THREADED_D_RSS_ZERO = TEST_PROFILING_PERFORMANCE_MULTI_THREADED_D_RSS_ZERO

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

# Test multithreaded performance with builtins.
# WARN This is very slow, typically 100x the runtime.
TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_WITH_BUILTINS = [
    (
        # Profiler parameters
        True, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT,
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in TEST_BINARY_RANGE
]

# Test multithreaded performance without builtins.
TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_WITHOUT_BUILTINS = [
    (
        # Profiler parameters
        False, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT,
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in TEST_BINARY_RANGE
]

# Select single type with default GC collect which does collect with argument 2.
TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_SINGLE_TYPE_WITH_GC = [
    (
        # Profiler parameters
        False, DEFAULT_ARGUMENT, ['StringAndTime', ], DEFAULT_ARGUMENT,
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in TEST_BINARY_RANGE
]

# Select single type with no GC collect
TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_SINGLE_TYPE_WITHOUT_GC = [
    (
        # Profiler parameters
        False, DEFAULT_ARGUMENT, ['StringAndTime', ], -1,
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in TEST_BINARY_RANGE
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
    generic_tracing_push_pop_to_list(None, 'MainThread', count, min_size, max_size)
    time_exec = time.perf_counter() - time_start
    print(
        f'Baseline, no tracing:'
        f' Time: {time_exec:10.6f} (s)'
        f' count {count}'
        f' min_size {min_size}'
        f' max_size {max_size}'
    )


# These are not that slow. Typically 0.5s each.
# @pytest.mark.slow
@pytest.mark.parametrize(
    # Test parameters
    'num_threads, count, min_size, max_size',
    TEST_NO_TRACING_BASELINE_PERFORMANCE_MULTI_THREADED_ARGS
)
def test_no_tracing_baseline_performance_multi_threaded(
        num_threads, count, min_size, max_size
):
    """Tests baseline with no Reference Tracing with multiple threads."""
    # print('test_reference_tracing_baseline_performance_multi_threaded()')
    threads = []
    for i in range(num_threads):
        threads.append(
            threading.Thread(
                target=generic_tracing_push_pop_to_list,
                args=(None, f'Thread-{chr(i + 65)}', count, min_size, max_size),
            ),
        ),
    time_start = time.perf_counter()
    # Start each thread
    for t in threads:
        t.start()
        # print(f'Started thread ident={t.ident}')
    # Wait for all threads to finish
    for t in threads:
        # print(f'Joining thread ident={t.ident}')
        t.join()
    time_exec = time.perf_counter() - time_start
    print(
        f'Baseline:'
        f' Time: {time_exec:10.6f} (s)'
        f' num_threads {num_threads:2d}'
        f' count {count:2d}'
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
    message = f'profile_to_temporary_file():'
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
        'MainThread', count, min_size, max_size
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


@pytest.mark.slow
@pytest.mark.parametrize(
    # Profiler parameters
    'd_rss_trigger'
    # Test parameters
    ', num_threads, count, min_size, max_size',
    TEST_PROFILING_PERFORMANCE_MULTI_THREADED_D_RSS_DEFAULT
    + TEST_PROFILING_PERFORMANCE_MULTI_THREADED_D_RSS_ZERO
)
def test_profiling_performance_multi_threaded(
        d_rss_trigger,
        num_threads, count, min_size, max_size
):
    """Tests Profiling multithreaded."""
    # message = f'test_profiling_performance_multi_threaded():'
    # Set up threads
    threads = []
    for i in range(num_threads):
        threads.append(
            threading.Thread(
                target=profile_to_temporary_file,
                args=(d_rss_trigger,
                      f'Thread-{chr(i + 65)}', count, min_size, max_size),
            ),
        ),
    time_start = time.perf_counter()
    # Start each thread
    for t in threads:
        t.start()
        # print(f'Started thread ident={t.ident}')
    # Wait for all threads to finish
    for t in threads:
        # print(f'Joining thread ident={t.ident}')
        t.join()
    time_exec = time.perf_counter() - time_start

    print(
        'Profile (multi thread):'
        f' Time: {time_exec:10.6f} (s)'
        f' d_rss_trigger {d_rss_trigger:d}'
        f' num_threads {num_threads:2d}'
        f' count {count:2d}'
        f' min_size {min_size}'
        f' max_size {max_size}'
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
        'MainThread', count, min_size, max_size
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


@pytest.mark.slow
@pytest.mark.parametrize(
    # Profiler parameters
    'd_rss_trigger'
    # Test parameters
    ', num_threads, count, min_size, max_size',
    TEST_TRACING_PERFORMANCE_MULTI_THREADED_D_RSS_DEFAULT
    + TEST_TRACING_PERFORMANCE_MULTI_THREADED_D_RSS_ZERO
)
def test_tracing_performance_multi_threaded(
        d_rss_trigger,
        num_threads, count, min_size, max_size
):
    """Tests Tracing multithreaded."""
    # message = f'test_profiling_performance_multi_threaded():'
    # Set up threads
    threads = []
    for i in range(num_threads):
        threads.append(
            threading.Thread(
                target=trace_to_temporary_file,
                args=(d_rss_trigger,
                      f'Thread-{chr(i + 65)}', count, min_size, max_size),
            ),
        ),
    time_start = time.perf_counter()
    # Start each thread
    for t in threads:
        t.start()
        # print(f'Started thread ident={t.ident}')
    # Wait for all threads to finish
    for t in threads:
        # print(f'Joining thread ident={t.ident}')
        t.join()
    time_exec = time.perf_counter() - time_start

    print(
        'Trace (multi thread):'
        f' Time: {time_exec:10.6f} (s)'
        f' d_rss_trigger {d_rss_trigger:d}'
        f' num_threads {num_threads:2d}'
        f' count {count:2d}'
        f' min_size {min_size}'
        f' max_size {max_size}'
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
        'MainThread', count, min_size, max_size
    )
    time_exec = time.perf_counter() - time_start
    file_lines = file_data.split(b"\n")
    print(
        'RefTrace (single thread):'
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


@pytest.mark.slow
@pytest.mark.skipif(not (sys.version_info.minor >= 13), reason='Python >= 3.13')
@pytest.mark.parametrize(
    # Profiler parameters
    'include_builtins, exclude_tp_names, include_tp_names, gc_collect_on_exit'
    # Test parameters
    ', num_threads, count, min_size, max_size',
    TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_WITH_BUILTINS
    + TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_WITHOUT_BUILTINS
    + TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_SINGLE_TYPE_WITH_GC
    + TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_SINGLE_TYPE_WITHOUT_GC
)
def test_reference_tracing_performance_multi_threaded(
        include_builtins, exclude_tp_names, include_tp_names, gc_collect_on_exit,
        num_threads, count, min_size, max_size
):
    """Tests Reference Tracing multithreaded."""
    message = f'test_reference_tracing_performance():'
    # Set up threads
    threads = []
    for i in range(num_threads):
        threads.append(
            threading.Thread(
                target=reference_tracing_to_temporary_file,
                args=(include_builtins, exclude_tp_names, include_tp_names, gc_collect_on_exit,
                      f'Thread-{chr(i + 65)}', count, min_size, max_size),
            ),
        ),
    time_start = time.perf_counter()
    # Start each thread
    for t in threads:
        t.start()
        # print(f'Started thread ident={t.ident}')
    # Wait for all threads to finish
    for t in threads:
        # print(f'Joining thread ident={t.ident}')
        t.join()
    time_exec = time.perf_counter() - time_start

    print(
        'RefTrace:'
        f' Time: {time_exec:10.6f} (s)'
        f' include_builtins {include_builtins:d}'
        f' exclude_tp_names {exclude_tp_names}'
        f' include_tp_names {include_tp_names}'
        f' gc_collect_on_exit {gc_collect_on_exit}'
        f' num_threads {num_threads:2d}'
        f' count {count:2d}'
        f' min_size {min_size}'
        f' max_size {max_size}'
    )


def main():
    print('START')
    MULTI_THREADED_TESTS = False

    print('BASELINE')
    # Baseline performance, single threaded, no reference tracing.
    for args in TEST_NO_TRACING_BASELINE_PERFORMANCE_SINGLE_THREADED_ARGS:
        test_no_tracing_baseline_performance_single_threaded(*args)
    if MULTI_THREADED_TESTS:
        # Baseline performance, multithreaded, no tracing.
        for args in TEST_NO_TRACING_BASELINE_PERFORMANCE_MULTI_THREADED_ARGS:
            test_no_tracing_baseline_performance_multi_threaded(*args)
    print('BASELINE - DONE')

    print('PROFILING')
    # Single threaded performance with a profiler
    for args in TEST_PROFILING_PERFORMANCE_SINGLE_THREADED_ARGS:
        test_profiling_performance_single_threaded(*args)
    if MULTI_THREADED_TESTS:
        for args in TEST_PROFILING_PERFORMANCE_MULTI_THREADED_D_RSS_DEFAULT:
            test_profiling_performance_multi_threaded(*args)
        for args in TEST_PROFILING_PERFORMANCE_MULTI_THREADED_D_RSS_ZERO:
            test_profiling_performance_multi_threaded(*args)
    print('PROFILING - DONE')

    print('TRACING')
    # Single threaded performance with a tracer
    for args in TEST_TRACING_PERFORMANCE_SINGLE_THREADED_ARGS:
        test_tracing_performance_single_threaded(*args)
    if MULTI_THREADED_TESTS:
        for args in TEST_TRACING_PERFORMANCE_MULTI_THREADED_D_RSS_DEFAULT:
            test_tracing_performance_multi_threaded(*args)
        for args in TEST_TRACING_PERFORMANCE_MULTI_THREADED_D_RSS_ZERO:
            test_tracing_performance_multi_threaded(*args)
    print('TRACING - DONE')

    print('REFERENCE TRACING')
    # Single threaded performance with a reference tracer
    for args in TEST_REFERENCE_TRACING_PERFORMANCE_SINGLE_THREADED_ARGS:
        test_reference_tracing_performance_single_threaded(*args)
    if MULTI_THREADED_TESTS:
        # Test multithreaded performance with a reference tracer with builtins.
        for args in TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_WITH_BUILTINS:
            test_reference_tracing_performance_multi_threaded(*args)
        # Test multithreaded performance with a reference tracer without builtins.
        for args in TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_WITHOUT_BUILTINS:
            test_reference_tracing_performance_multi_threaded(*args)
        # Select single type with a reference tracer default GC collect which does collect with argument 2.
        for args in TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_SINGLE_TYPE_WITH_GC:
            test_reference_tracing_performance_multi_threaded(*args)
        # Select single type with a reference tracer no GC collect
        for args in TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_SINGLE_TYPE_WITHOUT_GC:
            test_reference_tracing_performance_multi_threaded(*args)
    print('REFERENCE TRACING - DONE')

    print('FINISH')
    return 0


if __name__ == '__main__':
    exit(main())
