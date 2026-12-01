"""Deterministic multi-warehouse planning nodes; graph wiring is separate."""
from itertools import product
import time

WAREHOUSES = {'West': 250, 'East': 500}
SUPPLIERS = [('Atlas',8,7,1000),('Beacon',6,20,1000),('Cedar',9,3,500)]

def demand_node(s):
    return {'needs': {w:max(0,s['horizon']*s['demand'][w]-q) for w,q in s['stock'].items()}}

def transfer_node(s):
    stock=dict(s['stock']); actions=[]; cost=0
    for dest in stock:
        for src in stock:
            if src==dest: continue
            surplus=max(0,stock[src]-s['horizon']*s['demand'][src])
            need=max(0,s['horizon']*s['demand'][dest]-stock[dest])
            qty=min(surplus,need,max(0,s['budget']-cost))
            if qty and stock[dest]>=2*s['demand'][dest] and s['horizon']>=2:
                actions.append(dict(kind='transfer',source=src,destination=dest,units=qty,cost=qty,lead_days=2)); stock[src]-=qty; stock[dest]+=qty; cost+=qty
    return {'adjusted':stock,'transfers':actions,'transfer_cost':cost}

def purchase_node(s):
    # Enumerate all single-supplier-per-warehouse combinations; enforce shared capacity.
    choices=[]
    for w,q in s['adjusted'].items():
        need=max(0,s['horizon']*s['demand'][w]-q)
        options=[None]
        if need:
            # Transfers arrive after two days; initial stock must cover earlier demand.
            for name,price,lead,cap in SUPPLIERS:
                if need<=cap and lead<=s['horizon'] and q>=lead*s['demand'][w]:
                    options.append(dict(kind='purchase',source=name,destination=w,units=need,cost=price*need,lead_days=lead))
        choices.append(options)
    best=[]; score=(-1,0)
    for combo in product(*choices):
        actions=[a for a in combo if a]; cost=sum(a['cost'] for a in actions)
        if cost+s['transfer_cost']>s['budget']: continue
        if any(sum(a['units'] for a in actions if a['source']==n)>cap for n,_,_,cap in SUPPLIERS): continue
        rank=(sum(a['units'] for a in actions),-cost)
        if rank>score: best,score=actions,rank
    return {'purchases':best}

def validate_node(s):
    actions=s['transfers']+s['purchases']; cost=sum(a['cost'] for a in actions)
    remaining=dict(s['stock']); unmet={w:0 for w in remaining}
    for a in s['transfers']: remaining[a['source']]-=a['units']
    for day in range(s['horizon']):
        for a in actions:
            if a['lead_days']==day: remaining[a['destination']]+=a['units']
        for w in remaining:
            unmet[w]+=max(0,s['demand'][w]-remaining[w]); remaining[w]=max(0,remaining[w]-s['demand'][w])
    valid=cost<=s['budget'] and not any(unmet.values())
    return {'actions':actions,'cost':cost,'unmet':unmet,'status':('pending_approval' if actions else 'no_action') if valid else 'manual_review'}

NODES=[demand_node,transfer_node,purchase_node,validate_node]
def initial(stock,demand,horizon,budget):
    if set(stock)!=set(demand) or not stock or any(type(v)!=int or v<0 for v in [*stock.values(),*demand.values(),budget]) or type(horizon)!=int or not 1<=horizon<=90: raise ValueError('Invalid inputs')
    return dict(stock=stock,demand=demand,horizon=horizon,budget=budget,trace=[])

def timed(node,s):
    start=time.perf_counter(); result=node(s)
    return {**result,'trace':s['trace']+[{'node':node.__name__,'ms':round((time.perf_counter()-start)*1000,3)}]}

def run_reference(stock,demand,horizon,budget):
    s=initial(stock,demand,horizon,budget)
    for node in NODES: s.update(timed(node,s))
    return s
