# AM5 follow-up · Three repeat sessions

The first Test 001 session on AM5 took 1.7817 seconds for the median queued batch. In three subsequent sessions, the same measure ranged from **0.9004 to 0.9170 seconds**. The slowest of all 60 repeat batches took 0.946 seconds. The fastest of the original 20 took 1.6968 seconds.

| AM5 session | Queued tokens/s | Together tokens/s | Queued seconds | Together seconds |
| --- | ---: | ---: | ---: | ---: |
| [Original](../AM5-0.40.26/requests.csv) | 55.54 | 56.15 | 1.7817 | 1.7476 |
| R1 | 115.71 | 115.54 | 0.9140 | 0.8588 |
| R2 | 114.36 | 115.17 | 0.9170 | 0.8665 |
| R3 | 117.16 | 116.80 | 0.9004 | 0.8555 |

The reruns used the same Test 001 runner, model ID, Ollama 0.40.26, graphics driver and 4,096-token context. All 180 measured requests finished normally. No failed batches were excluded. Run `python verify.py` here to recalculate the six repeat rows by mode using [the request data](requests.csv). The rate is the median of 30 per-request decode rates. Each batch time counts once across 10 rounds per mode.

Only the reruns included GPU sampling. Ollama activity was observed on the RX 9070 XT. These sessions were close together and background load varied. The original run lacks comparable background records. We cannot identify the reason for the slowdown or generalize its size to a hardware ranking.

[Original report and test setup](../) · [Project Trinity](../../../)
