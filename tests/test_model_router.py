import pytest
from model_router import route

def test_local_adapter():
    result=route('7 days',250,20,'huggingface','test',lambda *_: ('{"horizon":7,"budget":1000}',20))
    assert result['intent']=={'horizon':7,'budget':1000}
    assert result['trace']['tokens']==20

def test_invalid_local_output():
    with pytest.raises(ValueError):
        route('bad',250,20,'huggingface','test',lambda *_: ('{"horizon":999,"budget":1000}',20))

def test_auto_mock(monkeypatch):
    monkeypatch.setenv('SUPPLYPILOT_PROVIDER','mock')
    assert route('test',250,20,'auto')['trace']['provider']=='mock'
