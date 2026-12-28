"""Recalculate Test 001 AM5 rerun medians from timing rows. Python standard library."""
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from statistics import median

def fmt(v,places):
    return str(v.quantize(D(1).scaleb(-places),rounding=ROUND_HALF_UP))

def check(ok):
    if not ok:
        raise ValueError('Unexpected number, job, stop condition or timing')

def main():
    with Path(__file__).with_name('requests.csv').open(encoding='utf8',newline='') as f:
        rows=list(csv.DictReader(f))
    check(len(rows)==180)
    durations=[]
    print('Run     Mode       tok/s   batch_s')
    for session in ('R1','R2','R3'):
        for mode in ('queued','together'):
            times=[]
            rates=[]
            for i in range(1,11):
                r=[v for v in rows if (v['run'],v['mode'],v['round'])==(session,mode,str(i))]
                check(len(r)==3 and {v['job'] for v in r}=={'Nova','Shadow','Rasputin'})
                check(len({v['batch_s'] for v in r})==1)
                times.append(D(r[0]['batch_s']))
                for v in r:
                    check(v['status']=='ok' and v['stop']=='stop')
                    check(int(v['output_tokens'])=={'Nova':9,'Shadow':29,'Rasputin':50}[v['job']])
                    check(0<D(v['first_visible_s'])<=D(v['finished_s'])<=times[-1])
                    rates.append(D(v['decode_tokens_s']))
                    check(rates[-1].is_finite() and rates[-1]>0)
            durations.extend(times)
            print(f"{session:<7} {mode:<10} {fmt(median(rates),2):>6}    {fmt(median(times),4)}")
    print('Longest batch',max(durations),'seconds')
if __name__=='__main__':
    main()
