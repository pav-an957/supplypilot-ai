from workflow import run_reference

def test_default():
    p=run_reference({'West':250,'East':500},{'West':20,'East':10},30,5000)
    assert p['status']=='pending_approval' and p['cost']==1100 and sum(p['unmet'].values())==0

def test_budget():
    p=run_reference({'West':250,'East':500},{'West':20,'East':10},30,0)
    assert p['cost']==0 and p['status']=='manual_review'

def test_no_demand():
    assert run_reference({'West':0},{'West':0},30,0)['status']=='no_action'

def test_immediate_shortage():
    assert run_reference({'West':0},{'West':20},30,5000)['status']=='manual_review'
