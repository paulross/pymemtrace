"""
Tests the cost of cPyMemTrace.
"""
import datetime
import faulthandler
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


class StringAndTime:
    """Just a recognisable class wit a datetime and a random string."""

    def __init__(self, size: int):
        self.now = datetime.datetime.now()
        self.str = ''.join(random.choices(string.printable, k=size))


def reference_tracing_push_pop_to_list(
        profiler: typing.Optional[cPyMemTrace.ReferenceTracing],
        thread_name: str, count: int, min_size: int, max_size: int
) -> None:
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


@pytest.mark.slow
@pytest.mark.skipif(not (sys.version_info.minor >= 13), reason='Python >= 3.13')
@pytest.mark.parametrize(
    # Test parameters
    'count, min_size, max_size',
    (
            (
                    # Test parameters
                    64, 1 << 16, 1 << 16
            ),
    )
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
    (
            (
                    # Profiler parameters
                    True, [], [], -1,
                    # Test parameters
                    1, 1 << 10, 1 << 10
            ),
    )
)
def test_reference_tracing_performance_single_threaded(
        include_builtins, exclude_tp_names, include_tp_names, gc_collect_on_exit,
        count, min_size, max_size
):
    """Tests Reference Tracing writing to a temporary file."""
    message = f'test_reference_tracing_performance():'
    with tempfile.NamedTemporaryFile() as file:
        kwargs = {
            'message': message,
            'filepath': file.name,
            'include_builtins': include_builtins,
        }
        # Non-None used profiler defaults.
        if exclude_tp_names is not None:
            kwargs['exclude_tp_names'] = exclude_tp_names
        if include_tp_names is not None:
            kwargs['include_tp_names'] = include_tp_names
        if gc_collect_on_exit is not None:
            kwargs['gc_collect_on_exit'] = gc_collect_on_exit
        with cPyMemTrace.ReferenceTracing(**kwargs) as profiler:
            time_start = time.perf_counter()
            assert profiler.log_file_path() == file.name
            reference_tracing_push_pop_to_list(profiler, 'Main Thread', count, min_size, max_size)
            time_exec = time.perf_counter() - time_start
        file.flush()
        file_data = file.read()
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
        # print()
        # print(' file_0_data '.center(75, '-'))
        # for line in file_data.split(b'\n'):
        #     print(line)
        # print(' file_0_data DONE '.center(75, '-'))


@pytest.mark.slow
@pytest.mark.skipif(not (sys.version_info.minor >= 13), reason='Python >= 3.13')
@pytest.mark.parametrize(
    # Test parameters
    'num_threads, count, min_size, max_size',
    (
            (
                    # Test parameters
                    1, 64, 1 << 16, 1 << 16
            ),
    )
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


if __name__ == '__main__':
    print('START')
    # # Baseline performance, single threaded, no reference tracing.
    # for args in [
    #     (
    #             # Test parameters
    #             64, 1 << 16, 1 << 16
    #     ),
    # ]:
    #     test_reference_tracing_baseline_performance_single_threaded(*args)
    # # Performance with a profiler
    # for args in [
    #     (
    #             # Profiler parameters
    #             True, None, None, None,
    #             # Test parameters
    #             64, 1 << 16, 1 << 16
    #     ),
    #     (
    #             # Profiler parameters
    #             False, None, None, None,
    #             # Test parameters
    #             64, 1 << 16, 1 << 16
    #     ),
    #     (
    #             # Profiler parameters
    #             False, None, ['StringAndTime', ], None,
    #             # Test parameters
    #             64, 1 << 16, 1 << 16
    #     ),
    #     (
    #             # Profiler parameters
    #             False, None, ['StringAndTime', ], -1,
    #             # Test parameters
    #             64, 1 << 16, 1 << 16
    #     ),
    # ]:
    #     test_reference_tracing_performance_single_threaded(*args)

    # Baseline performance, multi threaded, no reference tracing.
    for args in [
        (
                # Test parameters
                1, 64, 1 << 16, 1 << 16
        ),
        (
                # Test parameters
                2, 32, 1 << 16, 1 << 16
        ),
        (
                # Test parameters
                4, 16, 1 << 16, 1 << 16
        ),
        (
                # Test parameters
                8, 8, 1 << 16, 1 << 16
        ),
        (
                # Test parameters
                16, 4, 1 << 16, 1 << 16
        ),
        (
                # Test parameters
                32, 2, 1 << 16, 1 << 16
        ),
        (
                # Test parameters
                64, 1, 1 << 16, 1 << 16
        ),
    ]:
        test_reference_tracing_baseline_performance_multi_threaded(*args)

    print('FINISH')
