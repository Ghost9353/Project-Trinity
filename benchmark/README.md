# Trinity baseline 1.0

Compare three scripted requests to a single local Ollama text model. These synthetic prompts stand in for the three assistants. This is a timing test, not a test of reasoning quality or the full Trinity application.

## Run

Use Python 3.11+ and a running Ollama service with a local text model. Extract the folder to a writable location. Pause other inference work. On Windows double-click Run-Baseline.cmd and choose a model. Alternatively run `python baseline.py` here. For a short check use `python baseline.py --rounds 1`. No pip packages, downloads or administrator access are needed. Use a regular local model without cloud offloading or tools. The runner contacts only the local Ollama API. It stores no replies.

## Compare

One warm-up, then ten pairs of batches. The first mode alternates by round, and the three jobs rotate order. Queued requests run one at a time. Together submits three requests from separate threads. The server may still serialize them. All times start at batch submission, including queue time. Median wait pools time to first visible text over jobs in complete batches. Median batch time covers all three jobs. Look at stop reasons and token counts before comparing. A length stop signals possible truncation. Failed batches remain in the CSV but do not contribute to medians. Reject partial runs.

Check results/<UTC timestamp>/summary.json and requests.csv. Record CPU, GPU, RAM, OS, driver, GPU placement, Ollama parallelism and other workloads separately. Check placement with ollama ps during testing. Use matching model digests and settings on each PC. Differences across PCs reflect the entire system. Memory, power and accuracy need separate measurements. Do not infer them from latency.

Review custom model names and remove identifying details before sharing. No results are uploaded automatically.
