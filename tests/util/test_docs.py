"""Just some scratch code to generate documentation from test data.

Based on example output:

Single Threaded LAS to HTML
---------------------------

(TotalDepth_3.14_dev_A) ➜  TotalDepth git:(develop) ✗ time tdlastohtml --log-process=0 example_data/LAS/data tmp/LASTOHTML_C

NOTE: REPEAT = 5 for all tests. Time = is the time per test.

----------------------------- RESULT REPEAT=5 -----------------------------
Time =    0.520 log file =        0 lines =        0 Message: "Baseline"
------------------------------- RESULT DONE -------------------------------
Common path: example_data/LAS/data
         Size In   Size Out     Time  Ratio %    ms/Mb Fail? Path
---------------- ---------- -------- -------- -------- ----- ----
         334,153     80,865    0.154  24.200%    482.6 False "DILLSON-1_WELL_LOGS_FILE-013.LIS_0.las"
         721,954    146,728    0.298  20.324%    432.9 False "DILLSON-1_WELL_LOGS_FILE-037.LIS_0.las"
         283,294     40,551    0.097  14.314%    357.2 False "DILLSON-1_WELL_LOGS_FILE-049.LIS_0.las"
Processed 3 files and 1,339,401 bytes in 2.852 s, 2232.6 ms/Mb
Bye, bye!
tdlastohtml example_data/LAS/data tmp/LASTOHTML_C  3.43s user 0.31s system 81% cpu 4.608 total


---------------------------------- RESULT ---------------------------------
Time =    5.636 log file =   56,625 lines =      268 Message: "cPyMemTrace.Profile d_rss_trigger=-1"
------------------------------- RESULT DONE -------------------------------
Common path: example_data/LAS/data
         Size In   Size Out     Time  Ratio %    ms/Mb Fail? Path
---------------- ---------- -------- -------- -------- ----- ----
         334,153     80,865    1.422  24.200%   4461.0 False "DILLSON-1_WELL_LOGS_FILE-013.LIS_0.las"
         721,954    146,728    3.038  20.324%   4413.0 False "DILLSON-1_WELL_LOGS_FILE-037.LIS_0.las"
         283,294     40,551    0.977  14.314%   3615.6 False "DILLSON-1_WELL_LOGS_FILE-049.LIS_0.las"
Processed 3 files and 1,339,401 bytes in 28.190 s, 22069.0 ms/Mb
Bye, bye!
tdlastohtml example_data/LAS/data tmp/LASTOHTML_C  15.08s user 13.80s system 98% cpu 29.253 total

---------------------------------- RESULT ---------------------------------
Time =   21.938 log file = 952,976,353 lines = 4,397,076 Message: "cPyMemTrace.Profile d_rss_trigger=0"
------------------------------- RESULT DONE -------------------------------
Common path: example_data/LAS/data
         Size In   Size Out     Time  Ratio %    ms/Mb Fail? Path
---------------- ---------- -------- -------- -------- ----- ----
         334,153     80,865    6.052  24.200%  18992.7 False "DILLSON-1_WELL_LOGS_FILE-013.LIS_0.las"
         721,954    146,728   16.638  20.324%  24165.5 False "DILLSON-1_WELL_LOGS_FILE-037.LIS_0.las"
         283,294     40,551    3.791  14.314%  14030.8 False "DILLSON-1_WELL_LOGS_FILE-049.LIS_0.las"
Processed 3 files and 1,339,401 bytes in 146.906 s, 115007.8 ms/Mb
Bye, bye!
tdlastohtml --log-process=0 example_data/LAS/data tmp/LASTOHTML_C  66.69s user 65.53s system 89% cpu 2:28.28 total

---------------------------------- RESULT ---------------------------------
Time =    7.207 log file =   54,062 lines =      256 Message: "cPyMemTrace.Trace d_rss_trigger=-1"
------------------------------- RESULT DONE -------------------------------
Common path: example_data/LAS/data
         Size In   Size Out     Time  Ratio %    ms/Mb Fail? Path
---------------- ---------- -------- -------- -------- ----- ----
         334,153     80,865    1.859  24.200%   5832.2 False "DILLSON-1_WELL_LOGS_FILE-013.LIS_0.las"
         721,954    146,728    4.079  20.324%   5924.6 False "DILLSON-1_WELL_LOGS_FILE-037.LIS_0.las"
         283,294     40,551    1.379  14.314%   5104.9 False "DILLSON-1_WELL_LOGS_FILE-049.LIS_0.las"
Processed 3 files and 1,339,401 bytes in 36.040 s, 28214.8 ms/Mb
Bye, bye!
tdlastohtml --log-process=0 example_data/LAS/data tmp/LASTOHTML_C  17.59s user 19.23s system 99% cpu 37.095 total

---------------------------------- RESULT ---------------------------------
Time =   31.200 log file = 1,515,309,911 lines = 6,997,483 Message: "cPyMemTrace.Trace d_rss_trigger=0"
------------------------------- RESULT DONE -------------------------------
Common path: example_data/LAS/data
         Size In   Size Out     Time  Ratio %    ms/Mb Fail? Path
---------------- ---------- -------- -------- -------- ----- ----
         334,153     80,865    7.173  24.200%  22509.9 False "DILLSON-1_WELL_LOGS_FILE-013.LIS_0.las"
         721,954    146,728   16.256  20.324%  23611.0 False "DILLSON-1_WELL_LOGS_FILE-037.LIS_0.las"
         283,294     40,551    5.570  14.314%  20617.2 False "DILLSON-1_WELL_LOGS_FILE-049.LIS_0.las"
Processed 3 files and 1,339,401 bytes in 228.079 s, 178556.1 ms/Mb
Bye, bye!
tdlastohtml --log-process=0 example_data/LAS/data tmp/LASTOHTML_C  94.74s user 108.59s system 88% cpu 3:49.49 total

---------------------------------- RESULT ---------------------------------
Time =    6.859 log file = 202,762,873 lines =  708,468 Message: "cPyMemTrace.ReferenceTracing include_builtins=False"
------------------------------- RESULT DONE -------------------------------
Common path: example_data/LAS/data
         Size In   Size Out     Time  Ratio %    ms/Mb Fail? Path
---------------- ---------- -------- -------- -------- ----- ----
         334,153     80,865    1.768  24.200%   5547.5 False "DILLSON-1_WELL_LOGS_FILE-013.LIS_0.las"
         721,954    146,728    3.508  20.324%   5094.5 False "DILLSON-1_WELL_LOGS_FILE-037.LIS_0.las"
         283,294     40,551    1.271  14.314%   4703.6 False "DILLSON-1_WELL_LOGS_FILE-049.LIS_0.las"
Processed 3 files and 1,339,401 bytes in 37.937 s, 29699.4 ms/Mb
Bye, bye!
tdlastohtml --log-process=0 example_data/LAS/data tmp/LASTOHTML_C  17.96s user 20.30s system 97% cpu 39.350 total

---------------------------------- RESULT ---------------------------------
Time =   34.645 log file = 1,182,005,924 lines = 4,152,294 Message: "cPyMemTrace.ReferenceTracing include_builtins=True"
------------------------------- RESULT DONE -------------------------------
Common path: example_data/LAS/data
         Size In   Size Out     Time  Ratio %    ms/Mb Fail? Path
---------------- ---------- -------- -------- -------- ----- ----
         334,153     80,865   10.389  24.200%  32601.6 False "DILLSON-1_WELL_LOGS_FILE-013.LIS_0.las"
         721,954    146,728   16.777  20.324%  24367.6 False "DILLSON-1_WELL_LOGS_FILE-037.LIS_0.las"
         283,294     40,551   10.062  14.314%  37244.1 False "DILLSON-1_WELL_LOGS_FILE-049.LIS_0.las"
Processed 3 files and 1,339,401 bytes in 229.656 s, 179790.8 ms/Mb
Bye, bye!
tdlastohtml --log-process=0 example_data/LAS/data tmp/LASTOHTML_C  75.40s user 133.53s system 90% cpu 3:50.65 total

---------------------------------- RESULT ---------------------------------
Time =    0.714 log file =    7,204 lines =       29 Message: "cPyMemTrace.ReferenceTracing include_builtins=False, include_tp_names=['LASSection,]"
------------------------------- RESULT DONE -------------------------------
Common path: example_data/LAS/data
         Size In   Size Out     Time  Ratio %    ms/Mb Fail? Path
---------------- ---------- -------- -------- -------- ----- ----
         334,153     80,865    0.167  24.200%    522.8 False "DILLSON-1_WELL_LOGS_FILE-013.LIS_0.las"
         721,954    146,728    0.341  20.324%    496.0 False "DILLSON-1_WELL_LOGS_FILE-037.LIS_0.las"
         283,294     40,551    0.138  14.314%    510.5 False "DILLSON-1_WELL_LOGS_FILE-049.LIS_0.las"
Processed 3 files and 1,339,401 bytes in 3.655 s, 2861.3 ms/Mb
Bye, bye!
tdlastohtml --log-process=0 example_data/LAS/data tmp/LASTOHTML_C  4.43s user 0.30s system 98% cpu 4.820 total

---------------------------------- RESULT ---------------------------------
Time =    0.731 log file =    6,058 lines =       25 Message: "cPyMemTrace.ReferenceTracing include_builtins=False, include_tp_names=['LASSection,] gc_collect_on_exit=-1"
------------------------------- RESULT DONE -------------------------------
Common path: example_data/LAS/data
         Size In   Size Out     Time  Ratio %    ms/Mb Fail? Path
---------------- ---------- -------- -------- -------- ----- ----
         334,153     80,865    0.187  24.200%    587.7 False "DILLSON-1_WELL_LOGS_FILE-013.LIS_0.las"
         721,954    146,728    0.400  20.324%    581.3 False "DILLSON-1_WELL_LOGS_FILE-037.LIS_0.las"
         283,294     40,551    0.142  14.314%    525.1 False "DILLSON-1_WELL_LOGS_FILE-049.LIS_0.las"
Processed 3 files and 1,339,401 bytes in 3.655 s, 2861.6 ms/Mb
Bye, bye!
tdlastohtml --log-process=0 example_data/LAS/data tmp/LASTOHTML_C  4.43s user 0.29s system 96% cpu 4.886 total



Checking the cost of mutex locks
--------------------------------

Example output, MBP 13inch, running on battery:

Branch: not_thread_safe:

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

Branch thread_safe:

/Users/engun/venvs/pymemtrace_3.13_debug_A/bin/python3.13 /Users/engun/Documents/workspace/pymemtrace/tests/test_cpymemtrace_perf.py
START
BASELINE
Baseline, no tracing: Time:   0.644171 (s) count 64 min_size 65536 max_size 65536
BASELINE - DONE
PROFILING
Profile (single thread): Time:  16.582930 (s) d_rss_trigger -1 count 64 min_size 65536 max_size 65536 File size 531,684 lines 2,908
Profile (single thread): Time:  73.399869 (s) d_rss_trigger 0 count 64 min_size 65536 max_size 65536 File size 3,255,286,914 lines 16,779,896
PROFILING - DONE
TRACING
Trace (single thread): Time:   5.217844 (s) d_rss_trigger -1 count 64 min_size 65536 max_size 65536 File size 653,746 lines 3,538
Trace (single thread): Time:  18.260049 (s) d_rss_trigger 0 count 64 min_size 65536 max_size 65536 File size 814,266,778 lines 4,197,318
TRACING - DONE
REFERENCE TRACING
RefTrace: Time:  68.189573 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 2,064,368,083 lines 8,391,832
RefTrace: Time:   0.689429 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 105,085 lines 519
RefTrace: Time:   0.685707 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 41,617 lines 261
RefTrace: Time:   0.687878 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 count 64 min_size 65536 max_size 65536 File size 41,617 lines 261
REFERENCE TRACING - DONE
FINISH

Process finished with exit code 0

Threading Performance
---------------------

/Users/engun/venvs/pymemtrace_3.13_debug_A/bin/python3.13 /Users/engun/Documents/workspace/pymemtrace/tests/test_cpymemtrace_perf.py
START
BASELINE
Baseline, no tracing: Time:   0.639174 (s) count 64 min_size 65536 max_size 65536
Baseline: Time:   0.633650 (s) num_threads  1 count 64 min_size 65536 max_size 65536
Baseline: Time:   0.645066 (s) num_threads  2 count 32 min_size 65536 max_size 65536
Baseline: Time:   0.653097 (s) num_threads  4 count 16 min_size 65536 max_size 65536
Baseline: Time:   0.643285 (s) num_threads  8 count  8 min_size 65536 max_size 65536
Baseline: Time:   0.656131 (s) num_threads 16 count  4 min_size 65536 max_size 65536
Baseline: Time:   0.648888 (s) num_threads 32 count  2 min_size 65536 max_size 65536
Baseline: Time:   0.631490 (s) num_threads 64 count  1 min_size 65536 max_size 65536
BASELINE - DONE
PROFILING
Profile (single thread): Time:  16.367920 (s) d_rss_trigger -1 count 64 min_size 65536 max_size 65536 File size 448,699 lines 2,357
Profile (single thread): Time:  76.350907 (s) d_rss_trigger 0 count 64 min_size 65536 max_size 65536 File size 3,439,862,268 lines 16,779,886
Profile (multi thread): Time:  16.643405 (s) d_rss_trigger -1 num_threads  1 count 64 min_size 65536 max_size 65536
Profile (multi thread): Time:  17.271067 (s) d_rss_trigger -1 num_threads  2 count 32 min_size 65536 max_size 65536
Profile (multi thread): Time:  17.818881 (s) d_rss_trigger -1 num_threads  4 count 16 min_size 65536 max_size 65536
Profile (multi thread): Time:  19.289463 (s) d_rss_trigger -1 num_threads  8 count  8 min_size 65536 max_size 65536
Profile (multi thread): Time:  22.924408 (s) d_rss_trigger -1 num_threads 16 count  4 min_size 65536 max_size 65536
Profile (multi thread): Time:  28.815154 (s) d_rss_trigger -1 num_threads 32 count  2 min_size 65536 max_size 65536
Profile (multi thread): Time:  32.696299 (s) d_rss_trigger -1 num_threads 64 count  1 min_size 65536 max_size 65536
Profile (multi thread): Time:  72.442631 (s) d_rss_trigger 0 num_threads  1 count 64 min_size 65536 max_size 65536
Profile (multi thread): Time:  72.238578 (s) d_rss_trigger 0 num_threads  2 count 32 min_size 65536 max_size 65536
Profile (multi thread): Time:  74.257288 (s) d_rss_trigger 0 num_threads  4 count 16 min_size 65536 max_size 65536
Profile (multi thread): Time:  79.084268 (s) d_rss_trigger 0 num_threads  8 count  8 min_size 65536 max_size 65536
Profile (multi thread): Time:  90.312267 (s) d_rss_trigger 0 num_threads 16 count  4 min_size 65536 max_size 65536
Profile (multi thread): Time: 105.254425 (s) d_rss_trigger 0 num_threads 32 count  2 min_size 65536 max_size 65536
Profile (multi thread): Time: 145.157400 (s) d_rss_trigger 0 num_threads 64 count  1 min_size 65536 max_size 65536
PROFILING - DONE
TRACING
Trace (single thread): Time:   4.877043 (s) d_rss_trigger -1 count 64 min_size 65536 max_size 65536 File size 589,519 lines 3,048
Trace (single thread): Time:  17.403005 (s) d_rss_trigger 0 count 64 min_size 65536 max_size 65536 File size 860,435,619 lines 4,197,317
Trace (multi thread): Time:   4.796097 (s) d_rss_trigger -1 num_threads  1 count 64 min_size 65536 max_size 65536
Trace (multi thread): Time:   5.002572 (s) d_rss_trigger -1 num_threads  2 count 32 min_size 65536 max_size 65536
Trace (multi thread): Time:   5.165588 (s) d_rss_trigger -1 num_threads  4 count 16 min_size 65536 max_size 65536
Trace (multi thread): Time:   5.501357 (s) d_rss_trigger -1 num_threads  8 count  8 min_size 65536 max_size 65536
Trace (multi thread): Time:   6.256073 (s) d_rss_trigger -1 num_threads 16 count  4 min_size 65536 max_size 65536
Trace (multi thread): Time:   6.532268 (s) d_rss_trigger -1 num_threads 32 count  2 min_size 65536 max_size 65536
Trace (multi thread): Time:   6.179339 (s) d_rss_trigger -1 num_threads 64 count  1 min_size 65536 max_size 65536
Trace (multi thread): Time:  17.719704 (s) d_rss_trigger 0 num_threads  1 count 64 min_size 65536 max_size 65536
Trace (multi thread): Time:  18.014489 (s) d_rss_trigger 0 num_threads  2 count 32 min_size 65536 max_size 65536
Trace (multi thread): Time:  18.871269 (s) d_rss_trigger 0 num_threads  4 count 16 min_size 65536 max_size 65536
Trace (multi thread): Time:  19.734446 (s) d_rss_trigger 0 num_threads  8 count  8 min_size 65536 max_size 65536
Trace (multi thread): Time:  21.900632 (s) d_rss_trigger 0 num_threads 16 count  4 min_size 65536 max_size 65536
Trace (multi thread): Time:  25.662221 (s) d_rss_trigger 0 num_threads 32 count  2 min_size 65536 max_size 65536
Trace (multi thread): Time:  29.007328 (s) d_rss_trigger 0 num_threads 64 count  1 min_size 65536 max_size 65536
TRACING - DONE

The following has line breaks for clarity:

REFERENCE TRACING
RefTrace: Time:  61.689185 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 2,299,337,091 lines 8,391,832
RefTrace: Time:   0.784811 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 117,329 lines 519
RefTrace: Time:   0.748363 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 46,637 lines 261
RefTrace: Time:   0.755158 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 count 64 min_size 65536 max_size 65536 File size 46,637 lines 261

RefTrace: Time:  63.314215 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  1 count 64 min_size 65536 max_size 65536
RefTrace: Time:  64.152003 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  2 count 32 min_size 65536 max_size 65536
RefTrace: Time:  63.940280 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  4 count 16 min_size 65536 max_size 65536
RefTrace: Time:  65.243909 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  8 count  8 min_size 65536 max_size 65536
RefTrace: Time:  67.773755 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 16 count  4 min_size 65536 max_size 65536
RefTrace: Time:  73.159303 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 32 count  2 min_size 65536 max_size 65536
RefTrace: Time:  85.899043 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 64 count  1 min_size 65536 max_size 65536

RefTrace: Time:   0.792399 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  1 count 64 min_size 65536 max_size 65536
RefTrace: Time:   0.757757 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  2 count 32 min_size 65536 max_size 65536
RefTrace: Time:   0.797570 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  4 count 16 min_size 65536 max_size 65536
RefTrace: Time:   0.854087 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  8 count  8 min_size 65536 max_size 65536
RefTrace: Time:   0.961957 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 16 count  4 min_size 65536 max_size 65536
RefTrace: Time:   1.109578 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 32 count  2 min_size 65536 max_size 65536
RefTrace: Time:   1.442843 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 64 count  1 min_size 65536 max_size 65536

RefTrace: Time:   0.751130 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads  1 count 64 min_size 65536 max_size 65536
RefTrace: Time:   0.761068 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads  2 count 32 min_size 65536 max_size 65536
RefTrace: Time:   0.796564 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads  4 count 16 min_size 65536 max_size 65536
RefTrace: Time:   0.840474 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads  8 count  8 min_size 65536 max_size 65536
RefTrace: Time:   0.966365 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads 16 count  4 min_size 65536 max_size 65536
RefTrace: Time:   1.083589 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads 32 count  2 min_size 65536 max_size 65536
RefTrace: Time:   1.420444 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads 64 count  1 min_size 65536 max_size 65536

RefTrace: Time:   0.736126 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads  1 count 64 min_size 65536 max_size 65536
RefTrace: Time:   0.767504 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads  2 count 32 min_size 65536 max_size 65536
RefTrace: Time:   0.762610 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads  4 count 16 min_size 65536 max_size 65536
RefTrace: Time:   0.761506 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads  8 count  8 min_size 65536 max_size 65536
RefTrace: Time:   0.757666 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads 16 count  4 min_size 65536 max_size 65536
RefTrace: Time:   0.793962 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads 32 count  2 min_size 65536 max_size 65536
RefTrace: Time:   0.782663 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads 64 count  1 min_size 65536 max_size 65536

REFERENCE TRACING - DONE
FINISH

Process finished with exit code 0

"""
import typing

import pytest


def list_table_as_lines(
        heading: str,
        widths: str,
        rows: typing.List[typing.List[str]]
) -> typing.List[str]:
    """Prepare a list table, for example:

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
    """
    ret = [
        f'.. list-table:: **{heading}**',
        f'   :widths: {widths}',
        f'   :header-rows: 1',
        '',
    ]
    for arow in rows:
        prefix = '   * - '
        for acol in arow:
            ret.append(f'{prefix}{acol}')
            prefix = '     - '
    return ret


# Based on:
# Source - https://stackoverflow.com/a/1094933
# Posted by Sridhar Ratnakumar, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-26, License - CC BY-SA 4.0
#
# Also: https://en.wikipedia.org/wiki/Binary_prefix#Specific_units_of_IEC_60027-2_A.2_and_ISO.2FIEC_80000
def sizeof_fmt(num, suffix="B"):
    for unit in ("", "Ki", "Mi", "Gi", "Ti", "Pi", "Ei", "Zi"):
        if abs(num) < 1024.0:
            # return f"{num:3.1f}{unit}{suffix}"
            return f"{num:.3g}{unit}{suffix}"
        num /= 1024.0
    return f"{num:.1f}Yi{suffix}"


def single_threaded_lastohtml_table():
    """Table based on time tdlastohtml --log-process=0 example_data/LAS/data tmp/LASTOHTML_C
    """
    table = [
        [
            'Test', 'Time (s)', 'Relative', 'Log Size', 'Log Lines', 'Notes',
        ],
        [
            'Baseline', '0.520', '0x', '0', '0', '',
        ],
        # Time =    5.636 log file =   56,625 lines =      268 Message: "cPyMemTrace.Profile d_rss_trigger=-1"
        [
            'Profile, sig. events', f'{5.636:.3g}', f'{5.636 / 0.520:.3g}x',
            sizeof_fmt(56625), '268', '``d_rss_trigger=-1``',
        ],
        # Time =   21.938 log file = 952,976,353 lines = 4,397,076 Message: "cPyMemTrace.Profile d_rss_trigger=0"
        [
            'Profile,  all events', f'{21.938:.3g}', f'{21.938 / 0.520:.3g}x',
            sizeof_fmt(952976353), '4,397,076', '``d_rss_trigger=0``',
        ],
        # Time =    7.207 log file =   54,062 lines =      256 Message: "cPyMemTrace.Trace d_rss_trigger=-1"
        [
            'Trace, sig events', f'{7.207:.3g}', f'{7.207 / 0.520:.3g}x',
            sizeof_fmt(54062), '256', '``d_rss_trigger=-1``',
        ],
        # Time =   31.200 log file = 1,515,309,911 lines = 6,997,483 Message: "cPyMemTrace.Trace d_rss_trigger=0"
        [
            'Trace, all events', f'{31.200:.3g}', f'{31.200 / 0.520:.3g}x',
            sizeof_fmt(1515309911), '6,997,483', '``d_rss_trigger=0``',
        ],
        # Time =    6.859 log file = 202,762,873 lines =  708,468 Message: "cPyMemTrace.ReferenceTracing include_builtins=False"
        [
            'Ref. Trace', f'{6.859:.3g}', f'{6.859 / 0.520:.3g}x',
            sizeof_fmt(202762873), '708,468', '``include_builtins=False``',
        ],
        # Time =   34.645 log file = 1,182,005,924 lines = 4,152,294 Message: "cPyMemTrace.ReferenceTracing include_builtins=True"
        [
            'Ref. Trace', f'{34.645:.3g}', f'{34.645 / 0.520:.3g}x',
            sizeof_fmt(1182005924), '4,152,294', '``include_builtins=True``',
        ],
        # Time =    0.714 log file =    7,204 lines =       29 Message: "cPyMemTrace.ReferenceTracing include_builtins=False, include_tp_names=['LASSection,]"
        [
            "Ref. Trace, single type", f'{0.714:.3g}',
            f'{0.714 / 0.520:.3g}x',
            sizeof_fmt(7204), '29', "``include_tp_names=['LASSection,]``",
        ],
        # Time =    0.731 log file =    6,058 lines =       25 Message: "cPyMemTrace.ReferenceTracing include_builtins=False, include_tp_names=['LASSection,] gc_collect_on_exit=-1"
        [
            "Ref. Trace, single type, no GC",
            f'{0.731:.3g}', f'{0.731 / 0.520:.3g}x',
            sizeof_fmt(6058), '25', "``include_tp_names=['LASSection,], gc_collect_on_exit=-1``",
        ],
    ]
    return list_table_as_lines(
        'Single Threaded Real World Application',
        '30' + (' 15' * 4) + ' 30',
        table,
    )


PERFORMANCE_OF_MUTEX_LOCKS = {
    'not_thread_safe': {
        'Baseline, no tracing': 0.634546,
        'Profile': {
            '``d_rss_trigger=-1``': 16.341617,
            '``d_rss_trigger=0``': 71.550425,
        },
        'Trace': {
            '``d_rss_trigger=-1``': 4.892242,
            '``d_rss_trigger=0``': 17.137513,
        },
        'RefTrace': {
            '``include_builtins=True``': 62.131349,
            '``include_builtins=False``': 0.740032,
            '``include_builtins=False, include_tp_names=["StringAndTime"]``': 0.662996,
            '``include_builtins=False, include_tp_names=["StringAndTime"]`` no GC': 0.650946,
        }
    },

    'thread_safe': {
        'Baseline, no tracing': 0.644171,
        'Profile': {
            '``d_rss_trigger=-1``': 16.582930,
            '``d_rss_trigger=0``': 73.399869,
        },
        'Trace': {
            '``d_rss_trigger=-1``': 5.217844,
            '``d_rss_trigger=0``': 18.260049,
        },
        'RefTrace': {
            '``include_builtins=True``': 68.189573,
            '``include_builtins=False``': 0.689429,
            '``include_builtins=False, include_tp_names=["StringAndTime"]``': 0.685707,
            '``include_builtins=False, include_tp_names=["StringAndTime"]`` no GC': 0.687878,
        }
    }
}


def get_dict_value(d, t):
    """Given a nested dictionary return the value corresponding to a tuple of keys."""
    while len(t) > 1:
        d = d[t[0]]
        t = t[1:]
    # print(f'TRACE: {d.keys()}')
    return d[t[-1]]


def performance_of_mutex_locks_table() -> typing.List[str]:
    table = [
        ['Test', 'No Locks (s)', 'With Locks (s)', '% Change', ]
    ]
    for key_tuple in (
            ('Baseline, no tracing',),
            ('Profile', '``d_rss_trigger=-1``'),
            ('Profile', '``d_rss_trigger=0``'),
            ('Trace', '``d_rss_trigger=-1``'),
            ('Trace', '``d_rss_trigger=0``'),
            ('RefTrace', '``include_builtins=True``'),
            ('RefTrace', '``include_builtins=False``'),
            ('RefTrace', '``include_builtins=False, include_tp_names=["StringAndTime"]``'),
            ('RefTrace', '``include_builtins=False, include_tp_names=["StringAndTime"]`` no GC'),
    ):
        value_not_thread_safe = get_dict_value(PERFORMANCE_OF_MUTEX_LOCKS['not_thread_safe'], key_tuple)
        value_thread_safe = get_dict_value(PERFORMANCE_OF_MUTEX_LOCKS['thread_safe'], key_tuple)
        row = [
            ', '.join(key_tuple),
            f'{value_not_thread_safe:.3g}',
            f'{value_thread_safe:.3g}',
            f'{100 * (value_thread_safe - value_not_thread_safe) / value_not_thread_safe:+.2g} %',
            # '',
        ]
        table.append(row)
    return list_table_as_lines(
        'Cost of Mutex Locks',
        '60' + (' 15' * 3),# + ' 30',
        table,
    )


def baseline_data_no_threads() -> float:
    """Returns based on:

BASELINE
Baseline, no tracing: Time:   0.639174 (s) count 64 min_size 65536 max_size 65536
...
BASELINE - DONE
"""
    return 0.639174


def baseline_data_by_threads() -> typing.Dict[int, float]:
    """Returns based on:

BASELINE
...
Baseline: Time:   0.633650 (s) num_threads  1 count 64 min_size 65536 max_size 65536
Baseline: Time:   0.645066 (s) num_threads  2 count 32 min_size 65536 max_size 65536
Baseline: Time:   0.653097 (s) num_threads  4 count 16 min_size 65536 max_size 65536
Baseline: Time:   0.643285 (s) num_threads  8 count  8 min_size 65536 max_size 65536
Baseline: Time:   0.656131 (s) num_threads 16 count  4 min_size 65536 max_size 65536
Baseline: Time:   0.648888 (s) num_threads 32 count  2 min_size 65536 max_size 65536
Baseline: Time:   0.631490 (s) num_threads 64 count  1 min_size 65536 max_size 65536
BASELINE - DONE
"""
    return {
        1: 0.633650,
        2: 0.645066,
        4: 0.653097,
        8: 0.643285,
        16: 0.656131,
        32: 0.648888,
        64: 0.631490,
    }


def baseline_multithreaded_table() -> typing.List[str]:
    baseline_no_threading = baseline_data_no_threads()
    baseline_with_threading = baseline_data_by_threads()
    # row = ['Ratio, no threading', ]
    row = ['Difference', ]
    for num_threads in sorted(baseline_with_threading.keys()):
        value = baseline_with_threading[num_threads] / baseline_no_threading
        # row.append(f'{value:.3g}x')
        value = (value - 1) * 100
        row.append(f'{value:+.2g}%')
    table = [
        ['Threads ->', ] + [str(k) for k in sorted(baseline_with_threading.keys())],
        row,
    ]
    # return list_table_as_lines(
    #     'Baseline with Threading',
    #     '50' + ' 15' * len(baseline_with_threading),
    #     table,
    # )
    return list_table_as_lines(
        'Baseline with Threading',
        '30' + ' 15' * len(baseline_with_threading),
        table,
    )


def profiling_data_single_thread() -> typing.Dict[
    str, typing.Dict[int, typing.Dict[str, typing.Union[str, int, float]]]]:
    """~Returns a dict of results for a single threaded test.
    Based on:

PROFILING
Profile (single thread): Time:  16.367920 (s) d_rss_trigger -1 count 64 min_size 65536 max_size 65536 File size 448,699 lines 2,357
Profile (single thread): Time:  76.350907 (s) d_rss_trigger 0 count 64 min_size 65536 max_size 65536 File size 3,439,862,268 lines 16,779,886
...
PROFILING - DONE
"""
    return {
        'd_rss_trigger': {
            -1: {
                'title': 'Profile sig. events',
                'time': 16.367920,
                'log_size': 448699,
                'log_lines': 2357,
            },
            0: {
                'title': 'Profile all events',
                'time': 76.350907,
                'log_size': 3439862,
                'log_lines': 16779886,
            },
        }
    }


def profiling_data_by_threads() -> typing.Dict[str, typing.Dict[int, typing.Dict[int, float]]]:
    """Based on:

PROFILING
...
Profile (multi thread): Time:  16.643405 (s) d_rss_trigger -1 num_threads  1 count 64 min_size 65536 max_size 65536
Profile (multi thread): Time:  17.271067 (s) d_rss_trigger -1 num_threads  2 count 32 min_size 65536 max_size 65536
Profile (multi thread): Time:  17.818881 (s) d_rss_trigger -1 num_threads  4 count 16 min_size 65536 max_size 65536
Profile (multi thread): Time:  19.289463 (s) d_rss_trigger -1 num_threads  8 count  8 min_size 65536 max_size 65536
Profile (multi thread): Time:  22.924408 (s) d_rss_trigger -1 num_threads 16 count  4 min_size 65536 max_size 65536
Profile (multi thread): Time:  28.815154 (s) d_rss_trigger -1 num_threads 32 count  2 min_size 65536 max_size 65536
Profile (multi thread): Time:  32.696299 (s) d_rss_trigger -1 num_threads 64 count  1 min_size 65536 max_size 65536
Profile (multi thread): Time:  72.442631 (s) d_rss_trigger 0 num_threads  1 count 64 min_size 65536 max_size 65536
Profile (multi thread): Time:  72.238578 (s) d_rss_trigger 0 num_threads  2 count 32 min_size 65536 max_size 65536
Profile (multi thread): Time:  74.257288 (s) d_rss_trigger 0 num_threads  4 count 16 min_size 65536 max_size 65536
Profile (multi thread): Time:  79.084268 (s) d_rss_trigger 0 num_threads  8 count  8 min_size 65536 max_size 65536
Profile (multi thread): Time:  90.312267 (s) d_rss_trigger 0 num_threads 16 count  4 min_size 65536 max_size 65536
Profile (multi thread): Time: 105.254425 (s) d_rss_trigger 0 num_threads 32 count  2 min_size 65536 max_size 65536
Profile (multi thread): Time: 145.157400 (s) d_rss_trigger 0 num_threads 64 count  1 min_size 65536 max_size 65536
PROFILING - DONE
"""
    return {
        'd_rss_trigger': {
            -1: {
                1: 16.643405,
                2: 17.271067,
                4: 17.818881,
                8: 19.289463,
                16: 22.924408,
                32: 28.815154,
                64: 32.696299,
            },
            0: {
                1: 72.442631,
                2: 72.238578,
                4: 74.257288,
                8: 79.084268,
                16: 90.312267,
                32: 105.254425,
                64: 145.157400,
            },
        }
    }


def profiling_baseline_table() -> typing.List[str]:
    baseline_value = baseline_data_no_threads()
    table = [
        ['Test', 'Time (s)', 'Time Rel.', 'Log Size', 'Log Lines', 'Notes', ],
        ['No tracing', f'{baseline_value:.3g}', '1x', '0', '0', 'Baseline execution', ]
    ]
    profiling_no_threading = profiling_data_single_thread()
    for d_rss_trigger in (-1, 0):
        value = profiling_no_threading['d_rss_trigger'][d_rss_trigger]['time']
        row = [
            profiling_no_threading['d_rss_trigger'][d_rss_trigger]['title'],
            f'{value:.3g}',
            f'{value / baseline_value:.3g}x',
            f"{sizeof_fmt(profiling_no_threading['d_rss_trigger'][d_rss_trigger]['log_size'])}",
            f"{profiling_no_threading['d_rss_trigger'][d_rss_trigger]['log_lines']:,d}",
            f'``d_rss_trigger={d_rss_trigger}``',
        ]
        table.append(row)
    return list_table_as_lines(
        'Profiling Cost, Single Threaded',
        '20' + (' 15' * 4) + ' 30',
        table,
    )


def profiling_multithreaded_table() -> typing.List[str]:
    profiling_no_threading = profiling_data_single_thread()
    profiling_with_threading = profiling_data_by_threads()
    table = [
        ['Threads ->'] + [str(k) for k in sorted(profiling_with_threading['d_rss_trigger'][0].keys())],
    ]
    for d_rss_trigger in (-1, 0):
        row = [f'``d_rss_trigger={d_rss_trigger}``']
        for num_threads in sorted(profiling_with_threading['d_rss_trigger'][d_rss_trigger].keys()):
            value = profiling_with_threading["d_rss_trigger"][d_rss_trigger][num_threads]
            value /= profiling_no_threading["d_rss_trigger"][d_rss_trigger]['time']
            # row.append(
            #     f'{value:.3g}x'
            # )
            value = (value - 1) * 100
            row.append(f'{value:+.2g}%')
        table.append(row)
    return list_table_as_lines(
        'Profiling with Threading',
        '50' + ' 15' * len(profiling_with_threading["d_rss_trigger"][d_rss_trigger]),
        table,
    )


def tracing_data_single_thread() -> typing.Dict[str, typing.Dict[int, typing.Dict[str, typing.Union[str, int, float]]]]:
    """~Returns a dict of results for a single threaded test.
    Based on:

TRACING
Trace (single thread): Time:   4.877043 (s) d_rss_trigger -1 count 64 min_size 65536 max_size 65536 File size 589,519 lines 3,048
Trace (single thread): Time:  17.403005 (s) d_rss_trigger 0 count 64 min_size 65536 max_size 65536 File size 860,435,619 lines 4,197,317
...
TRACING - DONE
"""
    return {
        'd_rss_trigger': {
            -1: {
                'title': 'Trace sig. events',
                'time': 4.877043,
                'log_size': 589519,
                'log_lines': 3048,
            },
            0: {
                'title': 'Trace all events',
                'time': 17.403005,
                'log_size': 860435619,
                'log_lines': 4197317,
            },
        }
    }


def tracing_data_by_threads() -> typing.Dict[str, typing.Dict[int, typing.Dict[int, float]]]:
    """Based on:

TRACING
...
Trace (multi thread): Time:   4.796097 (s) d_rss_trigger -1 num_threads  1 count 64 min_size 65536 max_size 65536
Trace (multi thread): Time:   5.002572 (s) d_rss_trigger -1 num_threads  2 count 32 min_size 65536 max_size 65536
Trace (multi thread): Time:   5.165588 (s) d_rss_trigger -1 num_threads  4 count 16 min_size 65536 max_size 65536
Trace (multi thread): Time:   5.501357 (s) d_rss_trigger -1 num_threads  8 count  8 min_size 65536 max_size 65536
Trace (multi thread): Time:   6.256073 (s) d_rss_trigger -1 num_threads 16 count  4 min_size 65536 max_size 65536
Trace (multi thread): Time:   6.532268 (s) d_rss_trigger -1 num_threads 32 count  2 min_size 65536 max_size 65536
Trace (multi thread): Time:   6.179339 (s) d_rss_trigger -1 num_threads 64 count  1 min_size 65536 max_size 65536
Trace (multi thread): Time:  17.719704 (s) d_rss_trigger 0 num_threads  1 count 64 min_size 65536 max_size 65536
Trace (multi thread): Time:  18.014489 (s) d_rss_trigger 0 num_threads  2 count 32 min_size 65536 max_size 65536
Trace (multi thread): Time:  18.871269 (s) d_rss_trigger 0 num_threads  4 count 16 min_size 65536 max_size 65536
Trace (multi thread): Time:  19.734446 (s) d_rss_trigger 0 num_threads  8 count  8 min_size 65536 max_size 65536
Trace (multi thread): Time:  21.900632 (s) d_rss_trigger 0 num_threads 16 count  4 min_size 65536 max_size 65536
Trace (multi thread): Time:  25.662221 (s) d_rss_trigger 0 num_threads 32 count  2 min_size 65536 max_size 65536
Trace (multi thread): Time:  29.007328 (s) d_rss_trigger 0 num_threads 64 count  1 min_size 65536 max_size 65536
TRACING - DONE
"""
    return {
        'd_rss_trigger': {
            -1: {
                1: 4.796097,
                2: 5.002572,
                4: 5.165588,
                8: 5.501357,
                16: 6.256073,
                32: 6.532268,
                64: 6.179339,
            },
            0: {
                1: 17.719704,
                2: 18.014489,
                4: 18.871269,
                8: 19.734446,
                16: 21.900632,
                32: 25.662221,
                64: 29.007328,
            },
        }
    }


def tracing_baseline_table() -> typing.List[str]:
    baseline_value = baseline_data_no_threads()
    table = [
        ['Test', 'Time (s)', 'Time Rel.', 'Log Size', 'Log Lines', 'Notes', ],
        ['No tracing', f'{baseline_value:.3g}', '1x', '0', '0', 'Baseline execution', ]
    ]
    tracing_no_threading = tracing_data_single_thread()
    for d_rss_trigger in (-1, 0):
        value = tracing_no_threading['d_rss_trigger'][d_rss_trigger]['time']
        row = [
            tracing_no_threading['d_rss_trigger'][d_rss_trigger]['title'],
            f'{value:.3g}',
            f'{value / baseline_value:.3g}x',
            f"{sizeof_fmt(tracing_no_threading['d_rss_trigger'][d_rss_trigger]['log_size'])}",
            f"{tracing_no_threading['d_rss_trigger'][d_rss_trigger]['log_lines']:,d}",
            f'``d_rss_trigger={d_rss_trigger}``',
        ]
        table.append(row)
    return list_table_as_lines(
        'Tracing Cost, Single Threaded',
        '20' + (' 15' * 4) + ' 30',
        table,
    )


# def tracing_baseline_table() -> typing.List[str]:
#     baseline_value = baseline_data_no_threads()
#     tracing_no_threading = tracing_data_single_thread()
#     table = [
#         ['Test', 'Relative Cost']
#     ]
#     for d_rss_trigger in (-1, 0):
#         row = [f'``d_rss_trigger={d_rss_trigger}``']
#         value = tracing_no_threading['d_rss_trigger'][d_rss_trigger]
#         value /= baseline_value
#         row.append(f'{value:.3g}x')
#         table.append(row)
#     return list_table_as_lines(
#         'Tracing Cost',
#         '60' + ' 30',
#         table,
#     )


def tracing_multithreaded_table() -> typing.List[str]:
    tracing_no_threading = tracing_data_single_thread()
    tracing_with_threading = tracing_data_by_threads()
    table = [
        ['Threads ->'] + [str(k) for k in sorted(tracing_with_threading['d_rss_trigger'][0].keys())],
    ]
    for d_rss_trigger in (-1, 0):
        row = [f'``d_rss_trigger={d_rss_trigger}``']
        for num_threads in sorted(tracing_with_threading['d_rss_trigger'][d_rss_trigger].keys()):
            value = tracing_with_threading["d_rss_trigger"][d_rss_trigger][num_threads]
            value /= tracing_no_threading["d_rss_trigger"][d_rss_trigger]['time']
            # row.append(
            #     f'{value:.3g}x'
            # )
            value = (value - 1) * 100
            row.append(f'{value:+.2g}%')
        table.append(row)
    return list_table_as_lines(
        'Tracing with Threading',
        '50' + ' 15' * len(tracing_with_threading["d_rss_trigger"][d_rss_trigger]),
        table,
    )


def reference_tracing_data_single_thread() -> typing.Dict[str, typing.Dict[str, typing.Union[str, int, float]]]:
    """~Returns a dict of results for a single threaded test.
    Based on:

REFERENCE TRACING
...
RefTrace: Time:  61.689185 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 2,299,337,091 lines 8,391,832
RefTrace: Time:   0.784811 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 117,329 lines 519
RefTrace: Time:   0.748363 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None count 64 min_size 65536 max_size 65536 File size 46,637 lines 261
RefTrace: Time:   0.755158 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 count 64 min_size 65536 max_size 65536 File size 46,637 lines 261
...
REFERENCE TRACING - DONE
"""
    return {
        'With builtins': {
            'time': 61.689185,
            'log_size': 2299337091,
            'log_lines': 8391832,
            'notes': '``include_builtins=True``',
        },
        'No builtins': {
            'time': 0.784811,
            'log_size': 589519,
            'log_lines': 3048,
            'notes': '``include_builtins=False``',
        },
        'Single type': {
            'time': 0.748363,
            'log_size': 46637,
            'log_lines': 261,
            'notes': '``include_tp_names=[\'StringAndTime\',]``',
        },
        'Single type, no GC': {
            'time': 0.755158,
            'log_size': 46637,
            'log_lines': 261,
            'notes': '``include_tp_names=[\'StringAndTime\',], gc_collect_on_exit=-1``',
        },
    }


def reference_tracing_data_by_threads() -> typing.Dict[str, typing.Dict[int, float]]:
    """Based on:

REFERENCE TRACING
...
RefTrace: Time:  63.314215 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  1 count 64 min_size 65536 max_size 65536
RefTrace: Time:  64.152003 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  2 count 32 min_size 65536 max_size 65536
RefTrace: Time:  63.940280 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  4 count 16 min_size 65536 max_size 65536
RefTrace: Time:  65.243909 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  8 count  8 min_size 65536 max_size 65536
RefTrace: Time:  67.773755 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 16 count  4 min_size 65536 max_size 65536
RefTrace: Time:  73.159303 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 32 count  2 min_size 65536 max_size 65536
RefTrace: Time:  85.899043 (s) include_builtins 1 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 64 count  1 min_size 65536 max_size 65536

RefTrace: Time:   0.792399 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  1 count 64 min_size 65536 max_size 65536
RefTrace: Time:   0.757757 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  2 count 32 min_size 65536 max_size 65536
RefTrace: Time:   0.797570 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  4 count 16 min_size 65536 max_size 65536
RefTrace: Time:   0.854087 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads  8 count  8 min_size 65536 max_size 65536
RefTrace: Time:   0.961957 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 16 count  4 min_size 65536 max_size 65536
RefTrace: Time:   1.109578 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 32 count  2 min_size 65536 max_size 65536
RefTrace: Time:   1.442843 (s) include_builtins 0 exclude_tp_names None include_tp_names None gc_collect_on_exit None num_threads 64 count  1 min_size 65536 max_size 65536

RefTrace: Time:   0.751130 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads  1 count 64 min_size 65536 max_size 65536
RefTrace: Time:   0.761068 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads  2 count 32 min_size 65536 max_size 65536
RefTrace: Time:   0.796564 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads  4 count 16 min_size 65536 max_size 65536
RefTrace: Time:   0.840474 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads  8 count  8 min_size 65536 max_size 65536
RefTrace: Time:   0.966365 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads 16 count  4 min_size 65536 max_size 65536
RefTrace: Time:   1.083589 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads 32 count  2 min_size 65536 max_size 65536
RefTrace: Time:   1.420444 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit None num_threads 64 count  1 min_size 65536 max_size 65536

RefTrace: Time:   0.736126 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads  1 count 64 min_size 65536 max_size 65536
RefTrace: Time:   0.767504 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads  2 count 32 min_size 65536 max_size 65536
RefTrace: Time:   0.762610 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads  4 count 16 min_size 65536 max_size 65536
RefTrace: Time:   0.761506 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads  8 count  8 min_size 65536 max_size 65536
RefTrace: Time:   0.757666 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads 16 count  4 min_size 65536 max_size 65536
RefTrace: Time:   0.793962 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads 32 count  2 min_size 65536 max_size 65536
RefTrace: Time:   0.782663 (s) include_builtins 0 exclude_tp_names None include_tp_names ['StringAndTime'] gc_collect_on_exit -1 num_threads 64 count  1 min_size 65536 max_size 65536
...
REFERENCE TRACING - DONE
"""
    return {
        'With builtins': {
            1: 63.314215,
            2: 64.152003,
            4: 63.940280,
            8: 65.243909,
            16: 67.773755,
            32: 73.159303,
            64: 85.899043,
        },
        'No builtins': {
            1: 0.792399,
            2: 0.757757,
            4: 0.797570,
            8: 0.854087,
            16: 0.961957,
            32: 1.109578,
            64: 1.442843,
        },
        'Single type': {
            1: 0.751130,
            2: 0.761068,
            4: 0.796564,
            8: 0.840474,
            16: 0.966365,
            32: 1.083589,
            64: 1.420444,
        },
        'Single type, no GC': {
            1: 0.736126,
            2: 0.767504,
            4: 0.762610,
            8: 0.761506,
            16: 0.757666,
            32: 0.793962,
            64: 0.782663,
        },
    }


def reference_tracing_baseline_table() -> typing.List[str]:
    # baseline_value = baseline_data_no_threads()
    # reference_tracing_no_threading = reference_tracing_data_single_thread()
    # table = [
    #     ['Test', 'Relative Cost']
    # ]
    # for test_name in (
    #         # 'No Tracing',
    #         'No Builtins',
    #         'With Builtins',
    #         '``[\'StringAndTime\',]``',
    #         '``[\'StringAndTime\',]``, No GC',
    # ):
    #     value = reference_tracing_no_threading[test_name]
    #     value /= baseline_value
    #     table.append([test_name, f'{value:.3g}x'])
    # return list_table_as_lines(
    #     'Reference Tracing Cost',
    #     '60' + ' 30',
    #     table,
    # )
    baseline_value = baseline_data_no_threads()
    table = [
        ['Test', 'Time (s)', 'Time Rel.', 'Log Size', 'Log Lines', 'Notes', ],
        ['No tracing', f'{baseline_value:.3g}', '1x', '0', '0', 'Baseline execution', ]
    ]
    tracing_no_threading = reference_tracing_data_single_thread()
    for test_name in (
            # 'No Tracing',
            'No builtins',
            'With builtins',
            'Single type',
            'Single type, no GC',
    ):
        value = tracing_no_threading[test_name]['time']
        row = [
            test_name,
            f'{value:.3g}',
            f'{value / baseline_value:.3g}x',
            f"{sizeof_fmt(tracing_no_threading[test_name]['log_size'])}",
            f"{tracing_no_threading[test_name]['log_lines']:,d}",
            f"{tracing_no_threading[test_name]['notes']}",
        ]
        table.append(row)
    return list_table_as_lines(
        'Tracing Cost, Single Threaded',
        '20' + (' 15' * 4) + ' 30',
        table,
    )


def reference_tracing_multithreaded_table() -> typing.List[str]:
    reference_tracing_no_threading = reference_tracing_data_single_thread()
    reference_tracing_with_threading = reference_tracing_data_by_threads()
    table = [
        ['Threads ->'] + [str(k) for k in sorted(reference_tracing_with_threading['No builtins'].keys())],
    ]
    for test_name in (
            # 'No Tracing',
            'No builtins',
            'With builtins',
            'Single type',
            'Single type, no GC',
    ):
        row = [test_name, ]
        for num_threads in sorted(reference_tracing_with_threading[test_name].keys()):
            value = reference_tracing_with_threading[test_name][num_threads]
            value /= reference_tracing_no_threading[test_name]['time']
            # row.append(
            #     f'{value:.3g}x'
            # )
            value = (value - 1) * 100
            row.append(f'{value:+.2g}%')
        table.append(row)
    return list_table_as_lines(
        'Reference Tracing with Threading',
        '50' + ' 15' * len(reference_tracing_with_threading[test_name]),
        table,
    )


def print_page():
    print()
    print('\n'.join(single_threaded_lastohtml_table()))

    print()
    print('\n'.join(performance_of_mutex_locks_table()))

    print()
    print("""Each tracing technique imposes a cost.
Here is a summary of those costs, with different tracing parameters compared with not tracing at all.
""")
    print("""Firstly using ``cPyMemTrace.Profile`` which reports total memory
usage for every function call/return for both C and Python sections.
This is more suitable for logging C code, for example Python’s C extensions.
This takes a parameter ``d_rss_trigger`` which determines how when events are logged.
The value -1 means that an event is only logged when the RSS changes by one page,
usually 4096 bytes.
A value 0 means every event is logged.
""")
    print('\n'.join(profiling_baseline_table()))
    print()
    print("""This is very invasive as every C function call and return is reported.
See :ref:`tech_notes-cpymemtrace_perf_single_threaded_profiling` for a
comparison with a "real world" application.
""")

    print()
    print("""Here are the results using ``cPyMemTrace.Trace``
that reports total memory usage
for every function call/return/line for Python sections.
This is more suitable for logging pure Python code.
This takes the same parameters as ``cPyMemTrace.Profile``.
""")
    print('\n'.join(tracing_baseline_table()))
    print()
    print("""This is less invasive than using ``cPyMemTrace.Profile``.
See :ref:`tech_notes-cpymemtrace_perf_single_threaded_tracing` for a
comparison with a "real world" application.
""")

    print()
    print("""Reference Tracing logs every allocation of an Python object.

""")
    print('\n'.join(reference_tracing_baseline_table()))
    print()
    print("""TODO:
""")


    print()
    print('\n'.join(baseline_multithreaded_table()))
    print()
    print("""TODO:
""")

    print()
    print('\n'.join(profiling_multithreaded_table()))
    print()
    print("""TODO:
""")

    print()
    print('\n'.join(tracing_multithreaded_table()))

    print()
    print("""TODO:
""")
    print()
    print('\n'.join(reference_tracing_multithreaded_table()))


def main() -> int:
    print_page()
    return 0


if __name__ == '__main__':
    exit(main())
