# Report 002 · Nova-first local scheduling

**Preliminary aggregate results — December 27, 2026.** The test measured scripted jobs, not live assistant quality or a controlled hardware ranking.

Each PC ran 12 paired comparisons of standard queue order versus Nova first. All six standard orders appeared twice, with mode order counterbalanced. Both used Ollama 0.40.26 and the same qwen2.5-coder:7b model, a 4,096-token context, seed 7, temperature 0 and a 96-token limit. All 144 requests finished normally.

| Measure | AM4 | AM5 |
| --- | ---: | ---: |
| Standard Nova median first text (ms) | 442.50 | 441.00 |
| Nova-first median first text (ms) | 58.25 | 48.45 |
| Median paired change: Nova first text (ms) | -373.85 | -393.35 |
| Median paired change: Shadow first text (ms) | +55.55 | +66.30 |
| Median paired change: Rasputin first text (ms) | +63.25 | +78.25 |
| Median paired change: whole batch finish (ms) | +6.30 | +6.40 |

Negative changes mean earlier. Paired medians are calculated after subtracting within pairs, not by subtracting the two mode medians. Nova responded earlier in all 16 comparisons in which she moved ahead; the remaining eight were same-order controls.

[Aggregate data (CSV)](summary.csv)

The saved results reported full model residency and context size, but do not identify the active adapter. One session per PC and the unresolved original AM5 slowdown limit generalization. These experiments do not show a consistent throughput improvement or test answer quality. The next proposed experiment compares all eight assignments of three jobs to two PCs.

Source: Project Trinity Lab, `Trinity-Report-002.pdf` and `Trinity-Lab-Benchmark-Update.pdf`, internal verification review. This public note contains aggregate results only; private runtime logs remain excluded.
