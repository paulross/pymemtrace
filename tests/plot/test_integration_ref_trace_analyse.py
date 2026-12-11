"""An integration tests that invokes ref_trace_analyse.py on the log files in the project root."""
import fnmatch
import os

import pytest

from pymemtrace.util import ref_trace_analyse

# This is the project root.
LOG_FILE_PATH = os.path.normpath(
    os.path.join(os.path.dirname(__file__), os.pardir, os.pardir, )
)
GNUPLOT_OUTPUT_PATH = os.path.normpath(
    os.path.join(os.path.dirname(__file__), os.pardir, os.pardir, 'tmp', 'gnuplot')
)
print(f'LOG_FILE_PATH: {LOG_FILE_PATH}')
print(f'GNUPLOT_OUTPUT_PATH: {GNUPLOT_OUTPUT_PATH}')

TEST_REF_TRACE_ANALYSE_PROCESS_FILE_PATH_ARGS = (
    (
        False,  # include_untracked
        False,  # recurse_files
        '',  # gnuplot_path
        '',  # gnuplot_types
        False,  # show_full_path
        False,  # include_historical
        False,  # recursive_log_files
    ),
    (False, False, GNUPLOT_OUTPUT_PATH, '', False, False, False,),
)


def gen_object_log_file_paths(root_dir: str, recursive: bool):
    """Generates a sorted sequence of log file paths from the root directory."""
    FNMATCH_PATTERN = '*_O_*.log'
    if recursive:
        for root, dirs, files in os.walk(root_dir):
            for file in sorted(files):
                if fnmatch.fnmatch(file, FNMATCH_PATTERN):
                    file_path = os.path.normpath(os.path.join(root, file))
                    yield file_path
    else:
        for file in sorted(os.listdir(root_dir)):
            if fnmatch.fnmatch(file, FNMATCH_PATTERN):
                file_path = os.path.normpath(os.path.join(LOG_FILE_PATH, file))
                yield file_path


@pytest.mark.parametrize(
    'include_untracked, recurse_files, gnuplot_path, gnuplot_types, show_full_path, include_historical, recursive_log_files',
    TEST_REF_TRACE_ANALYSE_PROCESS_FILE_PATH_ARGS,
)
def test_ref_trace_analyse_process_file_path(include_untracked: bool, recurse_files: bool,
                                             gnuplot_path: str, gnuplot_types: str,
                                             show_full_path: bool, include_historical: bool,
                                             recursive_log_files: bool):
    if gnuplot_path:
        print(f'TRACE gnuplot_path: {gnuplot_path}')
        os.makedirs(gnuplot_path, exist_ok=True)
    for file_path in gen_object_log_file_paths(LOG_FILE_PATH, recursive=recursive_log_files):
        print(f'Ref. Trace log file: {file_path}')
        result = ref_trace_analyse.process_file_path(
            file_path,
            include_untracked=include_untracked,
            recurse_files=recurse_files,
            gnuplot_path=gnuplot_path,
            gnuplot_types=gnuplot_types,
        )
        # print(result)
        print(
            '\n'.join(
                result.long_str_list(show_full_path=show_full_path, include_historical=include_historical,
                                     )
            )
        )
        # break

    # for root, dirs, files in os.walk(LOG_FILE_PATH):
    #     for file in sorted(files):
    #         if fnmatch.fnmatch(file, '*_O_*.log'):
    #             file_path = os.path.normpath(os.path.join(root, file))
    #             print(f'File: {file_path}')
    #             assert os.path.isfile(file_path)
    #             result = ref_trace_analyse.process_file_path(
    #                 file_path,
    #                 include_untracked=include_untracked,
    #                 recurse_files=recurse_files,
    #                 gnuplot_path=gnuplot_path,
    #                 gnuplot_types=gnuplot_types,
    #             )
    #             print(result)
    #             break


def main() -> int:
    for args in TEST_REF_TRACE_ANALYSE_PROCESS_FILE_PATH_ARGS:
        print(f'Args: {args}')
        test_ref_trace_analyse_process_file_path(*args)
    print('Bye, bye!')
    return 0


if __name__ == '__main__':
    exit(main())
