import os
import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title='SupplyPilot AI | Control Tower', layout='wide')
st.title('SupplyPilot AI | Control Tower')
st.caption('Supply chain decision support • Synthetic data • Simulation only')
with st.sidebar:
    st.header('Planning constraints')
    horizon=st.number_input('Planning horizon (days)',1,90,30)
    budget=st.number_input('Budget (USD)',0,100000,5000)
    st.subheader('West warehouse')
    ws=st.number_input('West stock',0,1000000,250)
    wd=st.number_input('West daily demand',0,100000,20)
    st.subheader('East warehouse')
    es=st.number_input('East stock',0,1000000,500)
    ed=st.number_input('East daily demand',0,100000,10)
    run=st.button('Generate simulation',type='primary')
request={'west':{'stock':ws,'daily_demand':wd},'east':{'stock':es,'daily_demand':ed},'horizon':horizon,'budget':budget}
if run:
    st.session_state.pop('simulation',None)
    try:
        api_url = os.getenv("API_URL", "http://127.0.0.1:8000")
        response = requests.post(
            f"{api_url.rstrip('/')}/v1/plan",
            json=request,
            timeout=120
        )   

        response.raise_for_status()
        st.session_state.simulation=(request,response.json())
    except (requests.RequestException,ValueError) as exc:
        st.error(f'API request failed: {exc}. Start the local API server first.')
if 'simulation' not in st.session_state:
    st.info('Set your constraints and select Generate simulation.')
    st.stop()
submitted,p=st.session_state.simulation
if submitted != request:
    st.warning('Inputs changed. Results below are from the previous submitted scenario.')
b=submitted['budget']; cost=p['cost']
a,c,d,e=st.columns(4)
a.metric('Estimated cost',f'${cost:,}')
c.metric('Remaining budget',f'${b-cost:,}')
d.metric('Reported unmet units',sum(p['unmet'].values()))
e.metric('Planning latency',f"{p['latency_ms']} ms")
st.subheader('Budget utilization')
st.progress(min(1.0,cost/b) if b else 0.0,text=f'${cost:,} of ${b:,}')
st.subheader('Warehouse demand and opening inventory')
rows=[{'Warehouse':name.title(),'Opening stock':submitted[name]['stock'],'Horizon demand':submitted[name]['daily_demand']*submitted['horizon']} for name in ('west','east')]
st.bar_chart(pd.DataFrame(rows).set_index('Warehouse'))
st.subheader('Proposed actions')
if p['actions']:
    df=pd.DataFrame(p['actions']); st.dataframe(df,use_container_width=True,hide_index=True)
    st.bar_chart(df.groupby('kind')['cost'].sum())
    st.download_button('Download proposed actions (CSV)',df.to_csv(index=False),'proposed_actions.csv','text/csv')
else: st.info('No actions proposed.')
st.write('Status:',p['status'])
st.caption('Request ID: '+p['request_id'])
st.warning('Simulation only. Aggregate unmet demand does not guarantee absence of interim stockouts. No orders are executed.')
with st.expander('Raw API response'): st.json(p)
