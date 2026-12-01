import streamlit as st
from dotenv import load_dotenv
from agent import run_agent, SUPPLIERS
load_dotenv()
st.set_page_config(page_title='SupplyPilot AI',layout='wide')
st.title('SupplyPilot AI | Agent prototype')
st.caption('Synthetic data. No real orders. Mock mode uses a fixed intent fixture.')
provider=st.selectbox('Provider',['mock','openai','anthropic'])
model=st.text_input('Model ID (required for live provider)') if provider!='mock' else None
request=st.text_area('Planning request','Plan replenishment for 30 days with a budget of $5000')
stock=st.number_input('Current inventory',min_value=0,value=250)
demand=st.number_input('Daily demand',min_value=0,value=20)
st.table([vars(s) for s in SUPPLIERS])
if st.button('Generate proposal'):
    st.session_state.pop('result',None)
    try:
        if provider!='mock' and not model: raise ValueError('Enter a model ID')
        st.session_state.result=run_agent(request,stock,demand,provider,model)
    except Exception as e:
        st.error(f'Planning failed ({type(e).__name__}). Check model, credentials and input. No order created.')
if 'result' in st.session_state:
    result=st.session_state.result
    st.json(result)
    if result['proposal']['status']=='pending_approval' and st.button('Approve displayed simulated proposal'):
        st.success('Approved for this session only. Nothing transmitted or persisted.')
