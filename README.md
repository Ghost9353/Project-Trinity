# Project Trinity

[Project website](https://project-trinity-lab.enthusiasticherring32.chatgpt.site) · [Project brief](https://project-trinity-lab.enthusiasticherring32.chatgpt.site/Trinity-Brief.pdf) · [Hardware proposal](https://project-trinity-lab.enthusiasticherring32.chatgpt.site/Trinity-Sponsorship.pdf) · [Roadmap](ROADMAP.md)

I’m Nathan Gregg, a field service technician in Mississippi. I’m building three local assistants called Shadow, Nova and Rasputin. I want to see whether a question about a parts list can get a quick answer while two other jobs are running.

## [Three Minds, One Valley · Frontier Origins, day 697](reports/frontier/8384/origins/day-697/)

Three local AI founders met all 24 settlement goals. Their valley had already lost 14 residents in one winter. I replayed 192 ways Shadow and Nova could have timed their garden work. **Every path reached 24/24 by day 697. Deaths after day 300 ranged from zero to 16.** These comparisons hold later orders fixed. The live study’s formal assessment is on day 1,095.

[Explore the 192 replays](https://project-trinity-lab.enthusiasticherring32.chatgpt.site/#origins) · [Read the report (PDF)](reports/frontier/8384/origins/day-697/Three-Minds-One-Valley-Day-697.pdf) · [Check the data](reports/frontier/8384/origins/day-697/) · [Day 300 baseline](reports/frontier/8384/origins/#day-300-baseline)

## [Report 002 · Giving Nova priority](reports/002/)

In the scripted queue test, Nova started answering sooner in all 16 paired comparisons where she moved forward. Median paired first-text gains were 374 ms on AM4 and 393 ms on AM5; whole-batch changes were about 6 ms later on both systems. These are preliminary timing results, not measures of answer quality.

## [Frontier · When did Shadow lose the chance to tie?](reports/frontier/8384/campaign/)

Three AI governors ran the same valley for **six simulated years**. Nova led five years straight. Rasputin closed a 38-point gap and tied Nova at 586. Shadow finished at 479 after 18 consecutive harvests. A fixed replay shows how the last chance to tie came in October of Year 5.

[Watch the 6:13 documentary](https://youtu.be/_1YrSh6rlgY) · [Explore the campaign](https://project-trinity-lab.enthusiasticherring32.chatgpt.site/#campaign) · [All 216 decisions](reports/frontier/8384/campaign/months.csv) · [Run the replay](reports/frontier/8384/campaign/verify.py)

## [Frontier · Why did the town with the most food finish last?](reports/frontier/8384/)

Three AI governors made 36 decisions across one simulated year. Shadow stored 442 food. Nova built homes in March, took the lead by one point and finished 29 ahead of Rasputin. The same records also supply 36 inputs for a future hardware comparison.

[Watch the Frontier match recap](https://youtu.be/dZoIYPwukJ0) · [Check the saved orders](reports/frontier/8384/orders.csv) · [Recalculate the scores](reports/frontier/8384/verify.py)

## [Report 001 · Three local AI jobs on two PCs](reports/001/)

On my AM4 server, sending all three jobs together shaved **25 ms** off the median time to finish the batch. I waited **427 ms longer** for Nova to start answering the parts question. On my AM5 desktop that wait changed by just 8 ms. All 120 measured requests finished normally across both PCs.

[Read the report (PDF)](reports/001/Trinity-Report-001.pdf) · [Inspect the 40 batches](reports/001/batches.csv) · [Download the report and data (ZIP)](https://project-trinity-lab.enthusiasticherring32.chatgpt.site/Trinity-Report-001-Data.zip)

**[AM5 follow-up](reports/001/reruns/)** · The original slowdown did not repeat. The median queued batch took 0.9004–0.9170 seconds in three repeat sessions, compared with 1.7817 seconds in the original.

## Watch the experiment

- [My local AI finished sooner. Why did I wait 427 ms longer?](https://youtu.be/XHg0p8f5ekk) · See the original Report 001 result for Nova’s first words. [Read the follow-up](reports/001/reruns/) for the repeat sessions on AM5.
- [One local AI, three jobs](https://youtu.be/QDnIbeM3MKU) · 42 seconds. See why the wait for Nova’s first words can tell a different story from the time it takes to finish all three jobs. The clocks illustrate the method.
- [Which list breaks this Python function?](https://www.youtube.com/shorts/IuQmJ5gbYSY) · 27 seconds. Try Rasputin’s code review question with `[0]` and `[]` before the answer appears.

On the [Project Trinity AI Lab channel](https://www.youtube.com/@TrinityLabGregg), tell me which model you ran and whether Nova started answering sooner with the jobs queued or submitted together. Please keep raw logs and personal details private.

## Run the benchmark

[Download 1.1 RC](https://project-trinity-lab.enthusiasticherring32.chatgpt.site/Trinity-Baseline-1.1-RC.zip) · [Read the source](benchmark/1.1-rc) · [Compare two summaries](https://project-trinity-lab.enthusiasticherring32.chatgpt.site/compare.html)

Extract the ZIP on each PC. Start Ollama, choose a local text model installed on both systems and run `Run-Baseline.cmd` on Windows or `python baseline.py` from the extracted folder. Use Python 3.11 or newer. Keep each results folder separate.

## Changes

- **1.1 release candidate** adds individual timing for Nova, prompt token counts, decode speed, a model memory snapshot after warm-up and a draft Markdown report. [Report 001](reports/001/) uses this version on both PCs.
- **[1.0](benchmark/README.md)** records queue-inclusive wait times and whole-batch completion times.

## First experiment

The baseline sends a service summary, a parts count and a Python review to one installed model. It compares a queue with simultaneous submission. Run the same model digest on both machines. Check wait times, total batch times and failure counts together. The prompts are fictional and the runner does not connect to my private assistants.

| Machine | Graphics | System memory |
| --- | --- | --- |
| Server | Radeon RX 7900 XT | 64 GB |
| Desktop | Radeon RX 9070 XT | 32 GB |

[Reporting template](REPORT.md) · [Nathan on GitHub](https://github.com/Ghost9353)

Hardware evaluation inquiries go to [projecttrinitylab@gmail.com](mailto:projecttrinitylab@gmail.com).

This repository contains the public test harness and research notes. The full application, credentials, conversations and logs stay private. Any equipment support will be identified alongside published results.
