"""
At the moment these produce a log file per test.
"""
import datetime
import faulthandler
import os
import pprint
import random
import string
import sys
import tempfile
import time
import typing

import pytest

from pymemtrace import cPyMemTrace


@pytest.mark.parametrize(
    'cls',
    (
            cPyMemTrace.Profile,
            cPyMemTrace.Trace,
    )
)
def test_profile_trace_log_file_header(cls):
    message = 'test_profile_trace_log_file_header():'
    with tempfile.NamedTemporaryFile() as file:
        with cls(0, message=message, filepath=file.name) as profiler:
            assert profiler.log_file_path() == file.name
            pass
        file.flush()
        file_data = file.read()
        assert file_data.startswith(bytes(message, 'ascii'))

        print()
        print(' file_data '.center(75, '-'))
        for line in file_data.split(b'\n'):
            print(line)
        print(' file_data DONE '.center(75, '-'))

        for line in file_data.split(b'\n'):
            if line.startswith(b'HDR:'):
                header_fields = line.split()
                # print(header_fields)
                assert header_fields == [
                    b'HDR:', b'Event', b'dEvent', b'Clock', b'PID', b'ThreadID', b'What', b'File', b'Line', b'Function', b'RSS', b'dRSS'
                ]
                break
        else:
            assert 0, 'No HDR: line found.'


@pytest.mark.skipif(not (sys.version_info.minor >= 13), reason='Python >= 3.13')
def test_reference_tracing_log_file_header():
    message = 'test_reference_tracing_log_file_header():'
    with tempfile.NamedTemporaryFile() as file:
        with cPyMemTrace.ReferenceTracing(message=message, filepath=file.name) as profiler:
            assert profiler.log_file_path() == file.name
            pass
        file.flush()
        file_data = file.read()
        print()
        print(' file_data '.center(75, '-'))
        for line in file_data.split(b'\n'):
            print(line)
        print(' file_data DONE '.center(75, '-'))
        assert file_data.startswith(bytes(message, 'ascii'))

        for line in file_data.split(b'\n'):
            if line.startswith(b'HDR:'):
                header_fields = line.split()
                # print(header_fields)
                assert header_fields == [
                    b'HDR:', b'Clock', b'PID', b'ThreadID', b'Address', b'TotalCnt', b'LiveCnt', b'Type', b'File', b'Line', b'Function', b'RSS', b'dRSS'
                ]
                break
        else:
            assert 0, 'No HDR: line found.'


if __name__ == '__main__':
    print('START')
    test_profile_trace_log_file_header(cPyMemTrace.Profile)
    test_profile_trace_log_file_header(cPyMemTrace.Trace)
    if sys.version_info.minor >= 13:
        test_reference_tracing_log_file_header()
    print('FINISH')
