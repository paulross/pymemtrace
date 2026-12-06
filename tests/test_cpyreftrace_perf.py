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
TEST_OBJECT_MIN_SIZE = 1 << 16
TEST_OBJECT_MAX_SIZE = 1 << 16

# Test specifications used by pytest and __main__.

# Baseline performance, single threaded, no reference tracing.
TEST_REFERENCE_TRACING_BASELINE_PERFORMANCE_SINGLE_THREADED_ARGS = [
    (
        # Test parameters
        TEST_OBJECT_COUNT, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ),
]

# Single threaded performance with a profiler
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

# (1, 2, 4, 8, 16, 32, 64)
BINARY_RANGE = tuple(1 << i for i in range(1 + int(math.log2(TEST_OBJECT_COUNT))))

# Baseline performance, multithreaded, no reference tracing.
TEST_REFERENCE_TRACING_BASELINE_PERFORMANCE_MULTI_THREADED_ARGS = [
    (
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in BINARY_RANGE
]

# Test multithreaded performance with builtins.
# WARN This is very slow, typically 100x the runtime.
TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_WITH_BUILTINS = [
    (
        # Profiler parameters
        True, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT,
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in BINARY_RANGE
]

# Test multithreaded performance without builtins.
TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_WITHOUT_BUILTINS = [
    (
        # Profiler parameters
        False, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT, DEFAULT_ARGUMENT,
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in BINARY_RANGE
]

# Select single type with default GC collect which does collect with argument 2.
TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_SINGLE_TYPE_WITH_GC = [
    (
        # Profiler parameters
        False, DEFAULT_ARGUMENT, ['StringAndTime', ], DEFAULT_ARGUMENT,
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in BINARY_RANGE
]

# Select single type with no GC collect
TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_SINGLE_TYPE_WITHOUT_GC = [
    (
        # Profiler parameters
        False, DEFAULT_ARGUMENT, ['StringAndTime', ], -1,
        # Test parameters
        i, TEST_OBJECT_COUNT // i, TEST_OBJECT_MIN_SIZE, TEST_OBJECT_MAX_SIZE
    ) for i in BINARY_RANGE
]


class StringAndTime:
    """Just a recognisable class with a datetime and a random string."""

    def __init__(self, size: int):
        self.now = datetime.datetime.now()
        self.str = ''.join(random.choices(string.printable, k=size))


def reference_tracing_push_pop_to_list(
        profiler: typing.Optional[cPyMemTrace.ReferenceTracing],
        thread_name: str, count: int, min_size: int, max_size: int
) -> None:
    """Creates a count of StringAndTime of min_size, max_size."""
    object_list = []
    for i in range(count):
        value = StringAndTime(random.randint(min_size, max_size))
        if profiler is not None:
            profiler.write_message_to_log(f'added item {i} at 0x{id(value):x} from thread {thread_name}')
        object_list.append(value)
    idx = len(object_list) - 1

    # if profiler is not None:
    #     print(f' reference_tracing_live_object_counts({thread_name}) '.center(75, '-'))
    #     pprint.pprint(cPyMemTrace.reference_tracing_live_object_counts())
    #     print(f' reference_tracing_live_object_counts({thread_name}) DONE '.center(75, '-'))

    while object_list:
        value = object_list.pop()
        if profiler is not None:
            profiler.write_message_to_log(f'removed item {idx} at 0x{id(value):x} from thread {thread_name}')
        idx -= 1


def reference_tracing_and_creating_profiler(
        include_builtins, exclude_tp_names, include_tp_names, gc_collect_on_exit,
        thread_name, count, min_size, max_size
):
    """Tests Reference Tracing writing creating a temporary file and a profiler and
    creating a count of StringAndTime of min_size, max_size.
    Returns the file data as a bytes object."""
    message = f'reference_tracing_and_creating_profiler():'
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
            reference_tracing_push_pop_to_list(profiler, thread_name, count, min_size, max_size)
        file.flush()
        file_data = file.read()
        return file_data


@pytest.mark.slow
@pytest.mark.skipif(not (sys.version_info.minor >= 13), reason='Python >= 3.13')
@pytest.mark.parametrize(
    # Test parameters
    'count, min_size, max_size',
    TEST_REFERENCE_TRACING_BASELINE_PERFORMANCE_SINGLE_THREADED_ARGS
)
def test_reference_tracing_baseline_performance_single_threaded(
        count, min_size, max_size
):
    """Tests baseline with no Reference Tracing."""
    time_start = time.perf_counter()
    reference_tracing_push_pop_to_list(None, 'Main Thread', count, min_size, max_size)
    time_exec = time.perf_counter() - time_start
    print(
        f'Baseline:'
        f' Time: {time_exec:10.6f} (s)'
        f' count {count}'
        f' min_size {min_size}'
        f' max_size {max_size}'
    )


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
    file_data = reference_tracing_and_creating_profiler(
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


@pytest.mark.slow
@pytest.mark.skipif(not (sys.version_info.minor >= 13), reason='Python >= 3.13')
@pytest.mark.parametrize(
    # Test parameters
    'num_threads, count, min_size, max_size',
    TEST_REFERENCE_TRACING_BASELINE_PERFORMANCE_MULTI_THREADED_ARGS
)
def test_reference_tracing_baseline_performance_multi_threaded(
        num_threads, count, min_size, max_size
):
    """Tests baseline with no Reference Tracing."""
    # print('test_reference_tracing_baseline_performance_multi_threaded()')
    threads = []
    for i in range(num_threads):
        threads.append(
            threading.Thread(
                target=reference_tracing_push_pop_to_list,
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
                target=reference_tracing_and_creating_profiler,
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


if __name__ == '__main__':
    print('START')
    # Baseline performance, single threaded, no reference tracing.
    for args in TEST_REFERENCE_TRACING_BASELINE_PERFORMANCE_SINGLE_THREADED_ARGS:
        test_reference_tracing_baseline_performance_single_threaded(*args)
    
    # Single threaded performance with a profiler
    for args in TEST_REFERENCE_TRACING_PERFORMANCE_SINGLE_THREADED_ARGS:
        test_reference_tracing_performance_single_threaded(*args)

    # Baseline performance, multithreaded, no reference tracing.
    for args in TEST_REFERENCE_TRACING_BASELINE_PERFORMANCE_MULTI_THREADED_ARGS:
        test_reference_tracing_baseline_performance_multi_threaded(*args)

    # Test multithreaded performance with builtins.
    for args in TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_WITH_BUILTINS:
        test_reference_tracing_performance_multi_threaded(*args)

    # Test multithreaded performance without builtins.
    for args in TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_WITHOUT_BUILTINS:
        test_reference_tracing_performance_multi_threaded(*args)

    # Select single type with default GC collect which does collect with argument 2.
    for args in TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_SINGLE_TYPE_WITH_GC:
        test_reference_tracing_performance_multi_threaded(*args)

    # Select single type with no GC collect
    for args in TEST_REFERENCE_TRACING_PERFORMANCE_MULTI_THREADED_ARGS_SINGLE_TYPE_WITHOUT_GC:
        test_reference_tracing_performance_multi_threaded(*args)

    print('FINISH')
