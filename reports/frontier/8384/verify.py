"""Replay the trade-only case 8384 from public data with Python 3.10+. Standard library only."""
import argparse
import csv
import json
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ROLES = ('Shadow', 'Nova', 'Rasputin')
TOWNS = ('Westhaven', 'Highridge', 'Reedbank')
DAYS = (0,31,59,90,120,151,181,212,243,273,304,334,365)
# Weather effects for this recorded year, plus the specific losses below.
WEATHER = (0,-6,-6,1,1,1,1,-11,5,5,1,1,-6)
LOSS = {2: (2,'wood'), 5: (0,'morale'), 9: (1,'food')}

def require(test, message):
    if not test:
        raise ValueError(message)

def read(name):
    with (ROOT/name).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))

def parts(t):
    return dict(residents_pts=3*t['people'], morale_pts=t['morale'],
                development_pts=5*t['farms']+8*t['tech']+4*t['walls']+t['capacity']//3,
                food_pts=min(t['food'],60)//3, wood_pts=min(t['wood'],45)//3)

def choices(t):
    available = ['Harvest','Logging']
    for name,cost,field,cap in (('Farm',18,'farms',6),('Homes',14,'capacity',60),
                                ('Research',16,'tech',5),('Palisade',12,'walls',4)):
        if t['wood'] >= cost and t[field] < cap:
            available.append(name)
    if t['food'] >= 10:
        available.append('Feast')
    return available

def compute(edits=None, verify=False):
    """Only the recorded events and trades. Optional project changes are separate replays."""
    edits = edits or {}
    orders = read('orders.csv')
    require(len(orders)==36,'Expected three orders in each of twelve months')
    towns = [dict(people=28,food=42,wood=25,morale=66,capacity=30,farms=2,tech=0,walls=0) for _ in ROLES]
    trust = {(0,1):0,(0,2):0,(1,2):0}
    records,workload = [],[]
    def snapshot(m):
        for i,t in enumerate(towns):
            points = sum(parts(t).values())
            records.append(dict(month=m, day=DAYS[m], governor=ROLES[i], town=TOWNS[i],score=points,**t))
    snapshot(0)
    for m in range(1,13):
        old = deepcopy(towns)
        before = trust.copy()
        exchanges = []
        for i,t in enumerate(towns):
            r = orders[3*(m-1)+i]
            role = ROLES[i]
            require((r['month'],r['governor'])==(str(m),role),'Order or governor mismatch')
            j = TOWNS.index(r['trade_to'])
            require(i!=j,'Invalid trade partner')
            exchanges.append((i,j))
            work = edits.get((m,role),r['project'])
            require(work in choices(old[i]),'Unavailable project')
            # Every input sees the same start-of-month state. No recorded answer or later state.
            loss = LOSS.get(m)
            workload.append(dict(month=m,governor=role,town=TOWNS[i],
                dawn={name:old[k] for k,name in enumerate(TOWNS)},
                forecast_food=WEATHER[m],local_loss=([TOWNS[loss[0]],loss[1],10] if loss else None),
                available_projects=choices(old[i]),
                trust={TOWNS[k]:before[tuple(sorted((i,k)))] for k in range(3) if k!=i}))
            if work=='Harvest':
                t['food']+=20
            elif work=='Logging':
                t['wood']+=18
            elif work=='Feast':
                t['food']-=10
                t['morale']+=14
            else:
                field,cost,delta={'Homes':('capacity',14,6),'Farm':('farms',18,1),
                    'Research':('tech',16,1),'Palisade':('walls',12,1)}[work]
                t['wood']-=cost
                t[field]+=delta
            t['wood']+=3
            t['food']+=max(0,8+4*t['farms']+2*t['tech']+t['people']//5+WEATHER[m])
            if loss and loss[0]==i:
                t[loss[1]]=max(0,t[loss[1]]-10)
        for i,j in exchanges:
            edge=tuple(sorted((i,j)))
            for k in (i,j):
                towns[k]['food']+=8 if before[edge]>=2 else 5
                towns[k]['wood']+=3
            trust[edge]=min(3,trust[edge]+1)
        for t in towns:
            t['food']-=t['people']
            require(t['food']>=0,'This case checker only covers fully fed towns')
            t['morale']+=2 if t['food']>=18 else -2
            growth=2 if t['morale']>=62 and t['food']>=18 else int(t['morale']>=48)
            t['people']=min(t['capacity'],t['people']+growth)
            t['morale']=min(t['morale'],100)
        snapshot(m)
    finals=[]
    for rank,t in enumerate(sorted(records[-3:], key=lambda x:-x['score']),1):
        finals.append(dict(rank=rank,governor=t['governor'],town=t['town'],score=t['score'],**parts(t)))
    if verify:
        for table,actual in [('states.csv',records),('standings.csv',finals)]:
            expected=read(table)
            require(len(expected)==len(actual),'Row count mismatch in '+table)
            for i,(a,e) in enumerate(zip(actual,expected)):
                require({k:str(v) for k,v in a.items()}==e,f'{table} differs at row {i+2}')
    return records,finals,workload

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write-workload',type=Path,metavar='NEW.jsonl',
                   help='Write 36 reconstructed public inputs for a separate hardware test')
    args=p.parse_args()
    rows,finals,work=compute(verify=True)
    require([r['score'] for r in finals]==[300,271,245],'Unexpected finish')
    require([r['score'] for r in rows[9:11]]==[221,222],'March mismatch')
    require([r['project'] for r in read('orders.csv')[18::3]]==['Harvest']*6,'Harvest mismatch')
    print('Recorded match verified. 36 orders, 39 town states including the start, 3 final totals.')
    for r in finals:
        print(r['governor'],r['score'])
    _,alternate,_=compute({(7,'Rasputin'):'Homes',(8,'Rasputin'):'Homes'})
    require([(x['governor'],x['score']) for x in alternate]==[('Rasputin',306),('Nova',300),('Shadow',245)],'Replay mismatch')
    print('Separate what-if, with trades and weather fixed. Rasputin 306, Nova 300, Shadow 245.')
    if args.write_workload:
        with args.write_workload.open('x',encoding='utf8') as f:
            for item in work:
                f.write(json.dumps(item,sort_keys=True,separators=(',',':'))+'\n')
        print('Wrote 36 derived inputs without recorded choices or dialogue.')

if __name__=='__main__':
    main()
