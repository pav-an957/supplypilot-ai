from planner import SKU, Supplier, plan

def test_select_feasible_supplier():
    result = plan(SKU('A', 250, 20), [Supplier('late', 1, 20, 1000), Supplier('fast', 8, 7, 1000)])
    assert result['supplier'] == 'fast'
    assert result['required_units'] == 350
    assert result['estimated_cost'] == 2800

def test_budget():
    assert plan(SKU('A', 250, 20), [Supplier('fast', 8, 7, 1000)], budget=1)['status'] == 'manual_review'

def test_no_need():
    assert plan(SKU('A', 1000, 20), [])['status'] == 'no_action'

def test_capacity():
    assert plan(SKU('A', 250, 20), [Supplier('small', 1, 1, 10)])['status'] == 'manual_review'
