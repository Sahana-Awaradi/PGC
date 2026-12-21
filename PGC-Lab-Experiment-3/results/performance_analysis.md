# Performance Analysis

## Correctness and runtime

The CSV preserves both executions of the 10,000,000-increment comparison. Screenshot 04 starts with the tail of Run 1, which is already captured in screenshot 03. The overlapping rows are counted once.

Unsynchronized increments reached 10,000,000 with one thread in both runs. With two, four, or eight threads, all six unsynchronized results fell short. At eight threads the final counts were 1,315,884 and 1,821,659, or 13.16% and 18.22% of expected. The lost updates are consistent with concurrent read-modify-write operations on a shared counter. Those runtimes cannot establish a speedup for correctly completing the workload.

Critical, Atomic, and Lock reached 10,000,000 at every tested thread count. Atomic was the fastest synchronized mechanism in all eight matched comparisons. At four threads its mean runtime was 50.04% lower than Critical and 57.26% lower than Lock, calculated as (reference mean − atomic mean) / reference mean. Every synchronized mechanism took longer with multiple threads than with one thread in both runs. This is consistent with threads contending on a single shared counter, where successful updates must be serialized. Two runs under the captured GCC `-O0` configuration describe this workload and do not establish general scaling or hardware-level causes.

## Standalone demonstrations

- **Race condition.** The standalone counter returned 10,000,000 at one thread, 4,038,982 at four, and 6,607,124 at eight.
- **Critical and atomic.** Both standalone programs returned 10,000,000 at one, four, and eight threads. The paired four-thread shell timing showed 0.314 s for Critical and 0.159 s for Atomic. An earlier standalone Critical execution showed 0.296 s. These are separate from the comparison CSV.
- **Barrier.** All four threads printed their before-barrier message before any thread printed an after-barrier message. The barrier synchronizes the phases while allowing different print orders within each phase.
- **Semaphore.** The separately compiled executable produced `Counter=200000`. The captured output provides no timing for comparison with the OpenMP mechanisms.
