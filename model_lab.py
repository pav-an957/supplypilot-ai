import streamlit as st
from dotenv import load_dotenv
from evaluate import evaluate, summarize
from model_router import route
load_dotenv()
st.set_page_config(page_title='SupplyPilot Model Lab',layout='wide')
st.title('SupplyPilot | Model Lab')
st.caption('Synthetic intent extraction benchmark. Local first run includes model loading; cloud calls may cost money.')
provider=st.selectbox('Provider',['mock','huggingface','openai','anthropic'])
model=st.text_input('Model ID',value='Qwen/Qwen2.5-0.5B-Instruct' if provider=='huggingface' else '',key=provider) if provider!='mock' else None
if st.button('Run benchmark'):
    if provider!='mock' and not model: st.error('Enter a model ID')
    else:
        with st.spinner('Evaluating five scenarios...'):
            rows=evaluate(provider,model,runner=route)
        st.session_state.setdefault('runs',[]).append(rows)
for rows in st.session_state.get('runs',[]):
    st.subheader(f"{rows[0]['provider']} / {rows[0]['model'] or 'fixture'}")
    s=summarize(rows)
    a,b,c=st.columns(3); a.metric('Exact match',f"{s['accuracy']:.0%}"); b.metric('Passed',f"{s['passed']}/{s['cases']}"); c.metric('Mean latency',f"{s['mean_latency_ms']} ms")
    st.dataframe(rows)
