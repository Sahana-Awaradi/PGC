"""Plot both captured synchronization benchmark runs."""
import csv
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

graph_dir = Path(__file__).resolve().parent
with (graph_dir.parent / "results/execution_timing_summary.csv").open(
    newline="", encoding="utf-8"
) as file:
    samples = {
        (row["mechanism"], int(row["threads"]), int(row["run"])): row
        for row in csv.DictReader(file)
    }

threads = [1, 2, 4, 8]
fig, (runtime, accuracy) = plt.subplots(1, 2, figsize=(10.5, 4.4), layout="constrained")
fig.suptitle("Experiment 03 | Shared-counter synchronization", weight="bold")
for mechanism, color in [("Critical", "#355C9A"), ("Atomic", "#008479"), ("Lock", "#B75127")]:
    elapsed = [
        [1000 * float(samples[mechanism, count, run]["time_s"]) for run in (1, 2)]
        for count in threads
    ]
    runtime.plot(threads, [mean(times) for times in elapsed], marker="o",
                 color=color, label=f"{mechanism} mean")
    for count, times in zip(threads, elapsed):
        runtime.scatter([count, count], times, facecolors="white", edgecolors=color, s=21)
runtime.set_title("Runtime of correct synchronized updates")
runtime.set_ylabel("Runtime (ms)")
runtime.set_ylim(0, 500)
runtime.legend(frameon=False)

for run, color, marker in [(1, "#355C9A", "o"), (2, "#B75127", "s")]:
    counts = [samples["None", count, run] for count in threads]
    percentages = [100 * int(row["final_count"]) / int(row["expected_count"]) for row in counts]
    accuracy.plot(threads, percentages, marker=marker, color=color, label=f"Run {run}")
accuracy.axhline(100, color="#555555", linestyle="--", linewidth=1, label="Expected count")
accuracy.set_title("Unsynchronized final count")
accuracy.set_ylabel("Percentage of expected count")
accuracy.set_ylim(0, 108)
accuracy.legend(frameon=False, loc="lower left")

for axis in (runtime, accuracy):
    axis.set_xlabel("Threads")
    axis.set_xscale("log", base=2)
    axis.set_xticks(threads, threads)
    axis.grid(axis="y", alpha=0.25)
    axis.spines[["top", "right"]].set_visible(False)

fig.savefig(graph_dir / "synchronization_results.png", dpi=160)
