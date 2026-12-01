import numpy as np
import pytest
from rag_engine import retrieve, documents, answer
class FakeEncoder:
    def encode(self, texts, normalize_embeddings=True):
        return np.array([[1,0],[0,1],[1,0]])
def test_rank():
    hits = retrieve('question', k=1, encoder=FakeEncoder(), docs=[('a','a'),('b','b')])
    assert hits[0]['source']=='b'
def test_empty():
    assert retrieve('question', docs=[]) == []
    assert answer('question', []) == 'No policy documents retrieved.'
def test_blank():
    with pytest.raises(ValueError): retrieve(' ')
def test_documents():
    assert len(documents()) == 4
