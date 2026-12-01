"""Evaluate intent extraction and downstream planning; no real transactions."""
import argparse, json, time, sqlite3, uuid
from pathlib import Path
from agent import run_agent

CASES = [
 ('default','Plan replenishment for 30 days with a budget of $5000',30,5000),
 ('short','Plan for 7 days with a budget of $1000',7,1000),
 ('zero','Plan for 14 days with a budget of $0',14,0),
 ('long','Plan for 60 days with a budget of $9000',60,9000),
 ('paraphrase','I have 3000 dollars to cover the next 21 days',21,3000),
]

def evaluate(provider='mock', model=None, db='evaluation_runs.sqlite3', runner=run_agent):
    if provider != 'mock' and not model: raise ValueError('Specify a model ID')
    run_id=str(uuid.uuid4()); rows=[]
    for name,request,horizon,budget in CASES:
        start=time.perf_counter()
        row=dict(run_id=run_id,case=name,provider=provider,model=model,expected={'horizon':horizon,'budget':budget})
        try:
            result=runner(request,250,20,provider,model)
            row.update(actual=result['intent'],tokens=result['trace']['tokens'],error=None)
            row['passed']=row['actual']==row['expected']
        except Exception as exc:
            row.update(actual=None,tokens=None,error=type(exc).__name__,passed=False)
        row['latency_ms']=round((time.perf_counter()-start)*1000,2); rows.append(row)
    with sqlite3.connect(db) as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS evaluations (run_id TEXT, case_id TEXT, payload TEXT, PRIMARY KEY(run_id,case_id))')
        conn.executemany('INSERT INTO evaluations VALUES (?,?,?)',[(run_id,r['case'],json.dumps(r)) for r in rows])
    return rows

def summarize(rows):
    return {'cases':len(rows),'passed':sum(r['passed'] for r in rows),'accuracy':sum(r['passed'] for r in rows)/len(rows) if rows else 0,'mean_latency_ms':round(sum(r['latency_ms'] for r in rows)/len(rows),2) if rows else 0}

if __name__=='__main__':
    from dotenv import load_dotenv
    load_dotenv()
    p=argparse.ArgumentParser(); p.add_argument('--provider',choices=['mock','openai','anthropic'],default='mock'); p.add_argument('--model'); a=p.parse_args()
    rows=evaluate(a.provider,a.model); print(json.dumps({'summary':summarize(rows),'cases':rows},indent=2))
