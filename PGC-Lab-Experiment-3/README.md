# Parallel & GPU Computing (PGC) — Experiment 03

## Synchronization and Shared-Counter Correctness

Use OpenMP to compare unsynchronized increments, critical sections, atomic updates, and locks. The lab also demonstrates a four-thread barrier and a standalone semaphore example.

The supplied captures show the Ubuntu terminal on `worker1`, GCC 15.2.0, and a successful OpenMP check. The terminal directory is named `Experiment_05` and one log is named `experiment5_results.txt`. The screenshots are filed here under Experiment 03 as designated for this repository.

## Repository Structure

```text
README.md
results/
  execution_timing_summary.csv
  performance_analysis.md
  screenshots/                       Four original JPEGs
graphs/
  generate_plots.py
  synchronization_results.png
```

## Benchmark Summary

Each execution of `compare_sync` attempted 10,000,000 shared increments. The table shows the mean of the two captured runtimes for the three synchronized mechanisms.

| Threads | Critical (ms) | Atomic (ms) | Lock (ms) | Unsynchronized correct runs |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 115.15 | 68.35 | 118.30 | 2 of 2 |
| 2 | 317.20 | 155.00 | 423.80 | 0 of 2 |
| 4 | 366.20 | 182.95 | 428.05 | 0 of 2 |
| 8 | 330.70 | 163.25 | 387.05 | 0 of 2 |

All 24 synchronized measurements produced the expected count. Atomic was the fastest synchronized mechanism at every tested thread count in both executions. At four threads it averaged 182.95 ms, about half the critical-section runtime.

![Runtime and unsynchronized counter accuracy by thread count](graphs/synchronization_results.png)

See the [performance analysis](results/performance_analysis.md) and [32 benchmark measurements](results/execution_timing_summary.csv). To regenerate the chart with Python and Matplotlib installed, run `python graphs/generate_plots.py`.

## Execution Evidence

| ID | Terminal capture |
| --- | --- |
| 01 | [GCC and OpenMP setup, race condition, and critical section](results/screenshots/01_openmp_race_and_critical.jpeg) |
| 02 | [Atomic updates, shell timing, barrier ordering, and semaphore](results/screenshots/02_atomic_barrier_and_semaphore.jpeg) |
| 03 | [First complete synchronization benchmark](results/screenshots/03_comparison_run_1.jpeg) |
| 04 | [Second benchmark and overlapping tail of the first](results/screenshots/04_comparison_run_2.jpeg) |

The captured comparison was built with `gcc -O0 compare_sync.c -fopenmp -o compare_sync` and run with `./compare_sync`. The original C source and terminal log files were unavailable for publication.
