import streamlit as st
from graph_engine import build_graph
from workflow import initial
st.set_page_config(page_title='SupplyPilot | Operations',layout='wide')
st.title('SupplyPilot AI | Operations center')
st.caption('Synthetic single-SKU, two-warehouse simulation. Deterministic graph nodes, not live LLM agents.')
a,b=st.columns(2)
stock={'West':a.number_input('West stock',0,100000,250),'East':b.number_input('East stock',0,100000,500)}
demand={'West':a.number_input('West daily demand',0,10000,20),'East':b.number_input('East daily demand',0,10000,10)}
h=st.slider('Planning horizon',1,90,30); budget=st.number_input('Budget ($)',0,100000,5000)
if st.button('Run planning graph'):
    st.session_state.plan=build_graph().invoke(initial(stock,demand,h,budget)); st.session_state.approved=False
if 'plan' in st.session_state:
    p=st.session_state.plan
    a,b,c=st.columns(3); a.metric('Proposed cost',f"${p['cost']:,}"); b.metric('Unmet demand',sum(p['unmet'].values())); c.metric('Actions',len(p['actions']))
    st.write('Status:',p['status']); st.dataframe(p['actions']); st.bar_chart(p['needs']); st.subheader('Node traces'); st.dataframe(p['trace'])
    if p['status']=='pending_approval' and st.button('Approve displayed simulation'): st.session_state.approved=True
    if st.session_state.approved: st.success('Approved in session only. No real orders transmitted.')
