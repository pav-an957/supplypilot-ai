from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from workflow import NODES, initial, timed
class State(TypedDict,total=False):
    stock:dict; demand:dict; horizon:int; budget:int; trace:list; needs:dict; adjusted:dict; transfers:list; transfer_cost:int; purchases:list; actions:list; cost:int; unmet:dict; status:str

def build_graph():
    graph=StateGraph(State)
    for node in NODES:
        graph.add_node(node.__name__,lambda s,n=node:timed(n,s))
    names=[START]+[n.__name__ for n in NODES]+[END]
    for a,b in zip(names,names[1:]): graph.add_edge(a,b)
    return graph.compile()
