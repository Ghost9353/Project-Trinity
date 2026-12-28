# Project Trinity research roadmap

## Available today

- [Baseline 1.0](benchmark/README.md) compares queued and simultaneous requests on one local model.
- [Baseline 1.1 release candidate](benchmark/1.1-rc/README.md) adds a separate wait time for Nova, a snapshot of model VRAM after warm-up, prompt token counts, decode speed and a draft report. Automated checks use simulated replies.

## [Report 001 · Consumer Radeon systems](reports/001/)

Published December 27, 2026. Both PCs ran ten paired rounds with the same Qwen2.5 Coder 7B model and Ollama 0.40.26. The AM4 server finished each three-job batch in about half the time the AM5 desktop took at the median. The PCs also differed in CPU, memory, driver and Windows build.

The next question is whether giving the parts request priority reduces the wait for Nova without delaying the other jobs. That test can run on the existing hardware.

## Proposed follow-up studies

| Equipment | Experiment | What to measure |
| --- | --- | --- |
| 32 GB GPU | Swap cards in one host and increase the length of fictional service logs | Memory placement, time to first visible text and failures |
| 128 GB mini PC | Move the parts question to a dedicated machine | Client wait for Nova, answer correctness and overall batch time |
| 10 GbE network storage | Compare local reuse with one or two simultaneous model copies | Transfer, checksum validation and load time separately |

These studies depend on equipment availability. No manufacturer endorsement is implied.

## Data handling

Keep machine names, customer data, conversation history, tokens and personal paths private. Review all output before sharing. Report failures and limitations with the measurements.
