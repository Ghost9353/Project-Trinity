"""Trinity baseline 1.1. Local Ollama only. Python 3.11+."""
import argparse, csv, json, statistics, time, urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

tasks = {
    "Shadow": "Summarize this fictional log in one sentence. 08:00 test stand offline. 08:15 loose sensor found. 08:30 reconnected. 08:45 test passed.",
    "Nova": "The parts bin has 17 washers. Three kits each need 6 washers. How many more do I need? Answer in one sentence.",
    "Rasputin": "Review this Python function in one sentence. What input causes an error? def mean(xs): return sum(xs)/len(xs)"
}
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def api(path, payload=None):
    data = json.dumps(payload).encode() if payload else None
    req = urllib.request.Request("http://127.0.0.1:11434/api/"+path, data,
                                 {"Content-Type":"application/json"})
    return urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect()).open(req, timeout=180)

def generate(model, job, start):
    payload = dict(model=model, prompt=tasks[job], stream=True,
                   options=dict(temperature=0, seed=7, num_ctx=4096, num_predict=96))
    first = None
    try:
        with api("generate", payload) as response:
            for line in response:
                item = json.loads(line)
                if item.get("error"):
                    raise RuntimeError("server error")
                if first is None and item.get("response","").strip():
                    first = time.perf_counter()-start
                if item.get("done"):
                    if first is None:
                        raise ValueError("no visible output")
                    seconds=(item.get("eval_duration") or 0)/1e9
                    tokens=item.get("eval_count")
                    rate=round(tokens/seconds,3) if seconds>0 and tokens is not None else ""
                    return [job, round(first,4), round(time.perf_counter()-start,4),
                            item.get("eval_count",""), item.get("done_reason","done"), item.get("prompt_eval_count",""), rate, "ok"]
            raise EOFError("missing final event")
    except Exception as exc:
        return [job,"",round(time.perf_counter()-start,4),"","","","",type(exc).__name__]

def memory_snapshot(model):
    try:
        with api("ps") as response:
            for m in json.load(response)["models"]:
                if model in (m.get("name"),m.get("model")):
                    return m.get("size_vram")
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return None

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model")
    p.add_argument("--rounds",type=int,choices=range(1,11),default=10)
    a=p.parse_args()
    with api("tags") as f:
        models={m["name"]:m["digest"] for m in json.load(f)["models"]
                if not m.get("remote_host") and not m.get("remote_model") and "cloud" not in m["name"].lower()}
    if not models:
        raise SystemExit("No installed local model found. No download attempted.")
    model=a.model
    if not model:
        for n,name in enumerate(models,1):
            print(n,name)
        choice=int(input("Choose an installed local model by number: "))
        if not 1<=choice<=len(models):
            raise SystemExit("Invalid selection.")
        model=list(models)[choice-1]
    if model not in models:
        raise SystemExit("Choose an installed local model.")
    with api("version") as f:
        version=json.load(f)["version"]
    print("Warming up",model)
    warm=generate(model,"Shadow",time.perf_counter())
    if warm[-1]!="ok":
        raise SystemExit("Warm-up failed: "+warm[-1]+". Choose a text model with visible output within 96 tokens.")
    folder=Path("results")/datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    folder.mkdir(parents=True)
    summary=dict(protocol="1.1",model=model,digest=models[model],ollama=version,rounds=a.rounds)
    summary["warm_model_vram_bytes"]=memory_snapshot(model)
    modes=["queued","together"]
    batches={k:[] for k in modes}
    waits={k:[] for k in modes}
    rates={k:[] for k in modes}
    nova={k:[] for k in modes}
    failures={k:0 for k in modes}
    with (folder/"requests.csv").open("w",newline="") as f, ThreadPoolExecutor(3) as pool:
        w=csv.writer(f)
        w.writerow(["round","mode","job","first_visible_s","finished_s","output_tokens","stop","prompt_tokens","decode_tokens_s","status","batch_s"])
        for n in range(a.rounds):
            jobs=list(tasks)
            jobs=jobs[n%3:]+jobs[:n%3]
            for mode in (modes if n%2==0 else modes[::-1]):
                start=time.perf_counter()
                if mode=="queued":
                    rows=[generate(model,j,start) for j in jobs]
                else:
                    futures=[pool.submit(generate,model,j,start) for j in jobs]
                    rows=[future.result() for future in futures]
                total=round(time.perf_counter()-start,4)
                bad=sum(r[-1]!="ok" for r in rows)
                failures[mode]+=bad
                if not bad:
                    batches[mode].append(total)
                    rates[mode].extend(r[-2] for r in rows if r[-2]!="")
                    nova[mode].extend(r[1] for r in rows if r[0]=="Nova")
                    waits[mode].extend(r[1] for r in rows)
                for row in rows:
                    w.writerow([n+1,mode]+row+[total])
                f.flush()
                print(n+1,mode,total,"seconds,",bad,"errors")
    for mode in modes:
        summary[mode]=dict(median_decode_tokens_s=statistics.median(rates[mode]) if rates[mode] else None,
            median_nova_wait_s=statistics.median(nova[mode]) if nova[mode] else None,
            complete_batches=len(batches[mode]),failed_requests=failures[mode],
            median_batch_s=statistics.median(batches[mode]) if batches[mode] else None,
            median_wait_s=statistics.median(waits[mode]) if waits[mode] else None)
    (folder/"summary.json").write_text(json.dumps(summary,indent=2))
    with (folder/"Report-001.md").open("w",encoding="utf-8") as report:
        print("# Project Trinity | Report 001 • single-system measurements",file=report)
        print("\nDraft for review. Complete the hardware and disclosure notes before sharing.",file=report)
        print("\nRun status:", "incomplete or short" if a.rounds!=10 or any(failures.values()) else "10 paired rounds completed",file=report)
        print("\n|Mode|Median first text (s)|Nova wait (s)|Batch (s)|Decode (tokens/s)|Errors|\n|---|---:|---:|---:|---:|---:|",file=report)
        for k in modes:
            values=[summary[k][key] for key in ("median_wait_s","median_nova_wait_s","median_batch_s","median_decode_tokens_s","failed_requests")]
            print("|"+k+"|"+"|".join("N/A" if v is None else str(round(v,4)) for v in values)+"|",file=report)
        print("\nWarm model VRAM (bytes):",summary["warm_model_vram_bytes"] if summary["warm_model_vram_bytes"] is not None else "unavailable",file=report)
        print("\nTiming starts at batch submission. Medians exclude failed batches. Decode rate uses individual generation time. Review output lengths before drawing conclusions.",file=report)
        print("\nRecord the model digest, runtime, CPU, GPU placement, RAM, OS, drivers, parallel settings and hardware support here.",file=report)
    print("Results:",folder)
    if any(failures.values()):
        raise SystemExit("Incomplete run. Inspect errors before comparing.")
if __name__=="__main__":
    try:
        main()
    except (OSError,ValueError,KeyError) as e:
        raise SystemExit(f"{type(e).__name__}: check local Ollama, model selection and write permissions.")
