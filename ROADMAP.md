# Project Trinity research roadmap

## Available today

- [Baseline 1.0](benchmark/README.md) compares queued and simultaneous requests on one local model.
- [Baseline 1.1 release candidate](benchmark/1.1-rc/README.md) adds a separate wait time for Nova, a snapshot of model VRAM after warm-up, prompt token counts, decode speed and a draft report. Automated checks use simulated replies. Physical measurements are pending.

## Report 001 • Consumer Radeon systems

Run ten paired rounds on the server and desktop with the same model digest. Compare median wait for first visible text, Nova's wait and time to finish each batch. Record errors, truncation and driver versions. Differences reflect the entire system. Publish only reviewed results with equipment disclosures.

## Proposed follow-up studies

| Equipment | Experiment | What to measure |
| --- | --- | --- |
| 32 GB GPU | Swap cards in one host and increase the length of fictional service logs | Memory placement, time to first visible text and failures |
| 128 GB mini PC | Move the parts question to a dedicated machine | Client wait for Nova, answer correctness and overall batch time |
| 10 GbE network storage | Compare local reuse with one or two simultaneous model copies | Transfer, checksum validation and load time separately |

These studies depend on equipment availability. No manufacturer endorsement is implied.

## Data handling

Keep machine names, customer data, conversation history, tokens and personal paths private. Review all output before sharing. Report failures and limitations with the measurements.
