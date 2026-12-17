"""
At the moment these produce a log file per test.
"""
import sys
import tempfile

import pytest

from pymemtrace import cPyMemTrace


def test_profile_trace_log_has_pid_and_traceid():
    # print(
    #     f'TRACE: {cPyMemTrace.profile_trace_log_has_pid_and_traceid}'
    #     f' {id(cPyMemTrace.profile_trace_log_has_pid_and_traceid)}'
    #     f' {id(True)}'
    # )
    assert cPyMemTrace.profile_trace_log_has_pid_and_traceid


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
                    b'HDR:', b'Event', b'dEvent',
                    b'Clock', b'PID', b'ThreadID',
                    b'What', b'File', b'Line', b'Function',
                    b'RSS', b'dRSS'
                ]
                break
        else:
            assert 0, 'No HDR: line found.'


@pytest.mark.parametrize(
    'cls',
    (
            cPyMemTrace.Profile,
            cPyMemTrace.Trace,
    )
)
def test_profile_trace_log_file_row_first_field(cls):
    with tempfile.NamedTemporaryFile() as file:
        with cls(0, filepath=file.name) as profiler:
            assert profiler.log_file_path() == file.name
            pass
        file.flush()
        file_data = file.read()

        print()
        print(' file_data '.center(75, '-'))
        print(file_data.decode('ascii'))
        # for line in file_data.split(b'\n'):
        #     print(line)
        print(' file_data DONE '.center(75, '-'))

        row_first_fields = []
        for line in file_data.split(b'\n'):
            if line:
                first_field = line.split()[0]
                if first_field not in row_first_fields:
                    row_first_fields.append(first_field)
        # print(row_first_fields)
        assert row_first_fields == [b'SOF', b'HDR:', b'FRST:', b'NEXT:', b'LAST:', b'EOF',]


@pytest.mark.skipif(not (sys.version_info.minor >= 13), reason='Python >= 3.13')
def test_reference_tracing_log_has_pid_and_traceid():
    # print(
    #     f'TRACE: {cPyMemTrace.reference_tracing_log_has_pid_and_traceid}'
    #     f' {id(cPyMemTrace.reference_tracing_log_has_pid_and_traceid)}'
    #     f' {id(True)}'
    # )
    assert cPyMemTrace.reference_tracing_log_has_pid_and_traceid is True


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
                    b'HDR:', b'Clock',
                    b'PID', b'ThreadID',
                    b'Address', b'TotalCnt', b'LiveCnt', b'Type',
                    b'File', b'Line', b'Function',
                    b'RSS', b'dRSS'
                ]
                break
        else:
            assert 0, 'No HDR: line found.'


def main() -> int:
    print('START')
    test_profile_trace_log_has_pid_and_traceid()
    for profile_class in (cPyMemTrace.Profile, cPyMemTrace.Trace):
        test_profile_trace_log_file_header(profile_class)
        test_profile_trace_log_file_row_first_field(profile_class)
    if sys.version_info.minor >= 13:
        test_reference_tracing_log_file_header()
        test_reference_tracing_log_has_pid_and_traceid()
    print('FINISH')
    return 0


if __name__ == '__main__':
    exit(main())
