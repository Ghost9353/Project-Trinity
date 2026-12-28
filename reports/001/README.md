# Project Trinity · Report 001

**Three local AI jobs on two PCs** · Nathan Gregg · December 27, 2026

> **[Follow-up with three AM5 reruns](reruns/)** · The large gap described below was specific to the original sessions. The repeat AM5 queued medians were 0.9004–0.9170 seconds. The original data remain available for comparison.

In these two sessions, the AM4 server used about half the time the AM5 desktop needed for three short jobs on the same local model. On AM4, submitting all three requests together reduced the median batch time by about 25 ms. The median wait for the first words of Nova’s parts answer rose by about 427 ms. Nova started answering last in six of ten batches submitted together and three of ten queued batches.

[Two-page report](Trinity-Report-001.pdf) · [Batch timings and response order](batches.csv) · [Test protocol and source](https://github.com/Ghost9353/Project-Trinity/tree/main/benchmark/1.1-rc)

## Matched runs

Ollama 0.40.26 on both systems, model `qwen2.5-coder:7b`, 4,096-token context, one sequence slot. All 120 measured requests finished normally. No short or failed run was removed from the matched comparison. Values are medians.

| System | Mode | All jobs, first text (s) | Nova, first text (s) | Batch (s) | Decode (tokens/s) |
| --- | --- | ---: | ---: | ---: | ---: |
| AM4 | Queued | 0.3375 | 0.3375 | 0.8610 | 125.61 |
| AM4 | Together | 0.3684 | 0.7644 | 0.8355 | 124.95 |
| AM5 | Queued | 0.6437 | 0.6437 | 1.7817 | 55.54 |
| AM5 | Together | 0.6360 | 0.6360 | 1.7476 | 56.15 |

- AM4 server · [60 requests](AM4-0.40.26/requests.csv) · [Summary](AM4-0.40.26/summary.json)
- AM5 desktop · [60 requests](AM5-0.40.26/requests.csv) · [Summary](AM5-0.40.26/summary.json)
- Earlier AM4 reference · [60 requests](AM4-0.40.25-reference/requests.csv) · [Summary](AM4-0.40.25-reference/summary.json). This run used Ollama 0.40.25. It is separate because the runtime differs.

## Reproduce the comparison

Use [Baseline 1.1 RC](https://github.com/Ghost9353/Project-Trinity/tree/main/benchmark/1.1-rc) on each PC with the same local model. Run `python baseline.py --model qwen2.5-coder:7b --rounds 10` from the extracted benchmark directory. The model digest in both summary files was `dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364`. Check the version and full digest locally. Keep background work to a minimum and record it.

The runner warms up once, then rotates the job order and alternates the submission modes over ten paired rounds. Temperature was 0, seed 7 and the output limit was 96 tokens per request. Shadow summarized a fictional service log (29 output tokens), Nova counted washers (9) and Rasputin checked a Python function (50). These prompts simulate work for one local model. No replies were saved or scored.

## Read the data

Within each system and mode, take one `batch_s` per round, then the median of those 10 values. In the request files, each batch duration appears three times. Use all 30 `first_visible_s` values for the pooled wait or restrict to the 10 Nova rows for its wait. First text means the first non-whitespace response. All clocks start at batch submission and include queueing. `finished_s` is the time from batch submission to request completion. Decode speed uses the median of 30 per-request rates based on Ollama's generation durations. The batch file records response order by first visible text. Differences use unrounded medians. The model memory snapshot is not a peak measurement.

## Evidence and scope

- AM4 · Ryzen 9 5900XT, 64 GiB, RX 7900 XT, driver 32.0.32029.2010, Windows 11 build 26200, Python 3.13.5. The recorded ROCm selection followed the 7:18:19 p.m. Central start by 2.64 seconds. The RX 6600 did not share the load.
- AM5 · Ryzen 7 9850X3D, 32 GiB, RX 9070 XT, driver 32.0.32031.5009, Windows 11 build 26300, Python 3.12.10. The AM5 log shows the model on the RX 9070 XT. The preceding timestamp was 5:52:26 p.m. Central. The exact selection time is unavailable. The run began at 5:53:15 p.m. The 61 generation requests from 5:53:16 through 5:53:51 fit the expected warm-up and workload.
- Both logs show all 29 layers on the GPU, ROCm, one sequence slot and a 4,096-token context. The hardware, operating system builds and drivers differed. Background load was unrecorded. This small test compares whole systems and cannot attribute the gap to a single component.

Nathan Gregg supplied both existing Project Trinity systems. No equipment loan or payment was reported for this test. The package excludes raw server logs, personal paths, hostnames and private conversations.
