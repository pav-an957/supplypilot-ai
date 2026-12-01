from fastapi.testclient import TestClient
from service import app
client = TestClient(app)

def payload(budget=5000):
    return dict(west=dict(stock=250,daily_demand=20),east=dict(stock=500,daily_demand=10),horizon=30,budget=budget)

def test_health():
    assert client.get('/health').json()['status']=='ok'

def test_plan():
    r=client.post('/v1/plan',json=payload())
    assert r.status_code==200
    p=r.json(); assert p['simulation_only'] and p['cost']==1100 and p['status']=='pending_approval' and not any(p['unmet'].values())

def test_zero_budget():
    p=client.post('/v1/plan',json=payload(0)).json()
    assert p['cost']==0 and not p['actions'] and p['status']=='manual_review'

def test_invalid_budget():
    assert client.post('/v1/plan',json=payload(-1)).status_code==422

def test_invalid_horizon():
    p=payload(); p['horizon']=91
    assert client.post('/v1/plan',json=p).status_code==422

def test_strict_schema():
    p=payload(); p['budget']='5000'
    assert client.post('/v1/plan',json=p).status_code==422
