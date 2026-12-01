import sqlite3
from evaluate import evaluate,summarize

def test_mock_baseline(tmp_path):
    db=tmp_path/'runs.db'; rows=evaluate(db=db)
    assert summarize(rows)['passed']==1
    with sqlite3.connect(db) as c: assert c.execute('select count(*) from evaluations').fetchone()[0]==5

def test_failure_recorded(tmp_path):
    def fail(*args): raise RuntimeError('secret')
    rows=evaluate(db=tmp_path/'runs.db',runner=fail)
    assert summarize(rows)['passed']==0
    assert all(r['error']=='RuntimeError' for r in rows)
