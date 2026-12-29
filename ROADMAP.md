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

## [Frontier Origins · Day 300](reports/frontier/8384/origins/)

This daily simulation is distinct from the six-year monthly campaign. The interim data include the day-300 census and 1,920 fixed-order counterfactuals. Keep the live world unchanged through the day-525 census; track births, survival, gifts and founding goals. In a separate controlled study, vary named senders, visible health loss and direct appeals independently, then rotate models through matched starting conditions. Treat the ongoing report as preliminary.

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
