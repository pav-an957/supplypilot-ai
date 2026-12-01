import pytest
from agent import Intent, run_agent

def test_mock():
    result=run_agent('test',250,20)
    assert result['proposal']['required_units']==350
    assert result['proposal']['supplier']=='Atlas'
    assert result['trace']['provider']=='mock'

@pytest.mark.parametrize('raw',['{"horizon":0,"budget":5}','{"horizon":30,"budget":-1}','{"horizon":30,"budget":5,"supplier":"fake"}'])
def test_invalid_intent(raw):
    with pytest.raises(ValueError): Intent.model_validate_json(raw)
