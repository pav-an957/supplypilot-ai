import streamlit as st
from dotenv import load_dotenv
from evaluate import evaluate,summarize
load_dotenv()
st.set_page_config(page_title='SupplyPilot Evaluation Lab',layout='wide')
st.title('SupplyPilot | Evaluation Lab')
st.caption('Synthetic cases. Mock is a fixed fixture, not an LLM. Live providers may incur charges.')
provider=st.selectbox('Provider',['mock','openai','anthropic'])
model=st.text_input('Model ID') if provider!='mock' else None
if st.button('Run evaluation'):
    if provider!='mock' and not model: st.error('Enter a model ID available in your API account.')
    else:
        with st.spinner('Running cases...'): st.session_state.rows=evaluate(provider,model)
if 'rows' in st.session_state:
    rows=st.session_state.rows; s=summarize(rows)
    st.write('Evaluated provider:',rows[0]['provider'],rows[0]['model'] or '')
    a,b,c=st.columns(3); a.metric('Exact match',f"{s['accuracy']:.0%}"); b.metric('Passed',f"{s['passed']}/{s['cases']}"); c.metric('Mean latency',f"{s['mean_latency_ms']} ms")
    st.dataframe(rows); st.bar_chart({r['case']:r['latency_ms'] for r in rows})
    st.caption('Results persisted to evaluation_runs.sqlite3. Accuracy measures intent extraction only; not overall supply chain quality.')
