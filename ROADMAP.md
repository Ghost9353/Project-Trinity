# Project Trinity research roadmap

## Available today

- [Baseline 1.0](benchmark/README.md) compares queued and simultaneous requests on one local model.
- [Baseline 1.1 release candidate](benchmark/1.1-rc/README.md) adds a separate wait time for Nova, a snapshot of model VRAM after warm-up, prompt token counts, decode speed and a draft report. Automated checks use simulated replies.

## [Report 001 · Consumer Radeon systems](reports/001/)

Published December 27, 2026. Both PCs ran ten paired rounds with the same Qwen2.5 Coder 7B model and Ollama 0.40.26. The original AM4 median queued time was about half the AM5 time. [Three AM5 reruns](reports/001/reruns/) narrowed the difference to 39–56 ms. The PCs also differed in CPU, memory, driver and Windows build.

[Report 002](reports/002/) now records the preliminary Nova-first scheduling aggregates. The next timing comparison will measure all eight ways to assign three jobs to two PCs.

## [Frontier · Six-year campaign](reports/frontier/8384/campaign/)

The public replay now checks 216 monthly decisions and 18 year-end town records. Nova and Rasputin tied at 586. Fixed project substitutions show how much earlier Shadow needed to build. A proposed follow-up would give each governor identical starting conditions and vary whether the next project's score gain is visible.

## [Frontier · A recorded workload](reports/frontier/8384/)

This case covers twelve months in the River valley. The checker reconstructs 36 public starting positions for hardware tests. Future comparisons will hold these inputs fixed, record time to the first valid decision, track failed attempts and disclose model placement. A rematch that lets decisions change is a separate experiment.

## [Frontier Origins · Three Minds, One Valley](reports/frontier/8384/origins/day-697/)

The [day 525 census and day 697 follow-up](reports/frontier/8384/origins/day-697/Three-Minds-One-Valley-Day-697.pdf) are complete. In all 192 garden timing cases the valley reached 24/24. Only 21 avoided further deaths after day 300.

- Leave the original world unchanged. Compare winter days 700–789 with days 335–424, then check the same residents at day 790 and the formal verdict at day 1,095. Track deaths, missed rations and who received food while short.
- [Test winter forecasts separately](reports/frontier/8384/origins/day-697/NEXT.md). The planned pilot will compare 30 pairs of fresh decisions with or without a forecast. It has not run yet.
- Later, test named senders, visibility of neighboring health and direct requests independently.

## 2027 research priorities (proposed)

- First: archive and replay the recorded Frontier campaign in isolation, then pilot a matched resource-shortage comparison against an unchanged control. Record food-deficit months, population changes, recovery time and aid.
- Next: rotate agents through matched starting conditions, test recovery, compare communication and memory conditions, and replicate promising findings on unseen scenarios.
- Later: measure hardware bottlenecks on repeatable workloads before upgrading; assess sanitized practical jobs against a predefined grading guide.

No proposed trials are recorded as completed. Live states, raw logs and private correspondence remain outside the public repository.

## Proposed follow-up studies

| Equipment | Experiment | What to measure |
| --- | --- | --- |
| 32 GB GPU | Swap cards in one host and vary how many earlier Frontier turns each governor sees | Memory placement, time to first text and first valid order, failures |
| 128 GB mini PC | Move Nova to a dedicated machine and replay the same 12 months of starting positions | Wait for a valid Nova order, failed attempts and overall batch time |
| 10 GbE network storage | Compare local reuse with one or two simultaneous model copies | Transfer, file verification, model load and time to first valid order |

These studies depend on equipment availability. No manufacturer endorsement is implied.

## Data handling

Keep machine names, customer data, conversation history, tokens and personal paths private. Review all output before sharing. Report failures and limitations with the measurements.
