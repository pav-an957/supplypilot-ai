import streamlit as st
from rag_engine import retrieve, answer, evaluate_retrieval
st.set_page_config(page_title='SupplyPilot | Knowledge Lab', layout='wide')
st.title('SupplyPilot | Knowledge Lab')
st.caption('Synthetic policy documents. Advisory only; generated claims require review.')
q = st.text_area('Policy question', 'Can we purchase inventory with a zero budget?')
generate = st.checkbox('Generate answer using local Qwen', value=True)
if st.button('Retrieve policies'):
    try:
        with st.spinner('Retrieving documents and generating answer...'):
            hits = retrieve(q)
            if generate:
                st.subheader('Generated answer (unverified)')
                st.write(answer(q, hits))
            st.subheader('Retrieved source evidence')
            for h in hits:
                with st.expander(f"{h['source']} | cosine similarity {h['score']:.3f}", expanded=True):
                    st.text(h['text'])
    except Exception as exc:
        st.error(f'{type(exc).__name__}: {exc}')
if st.button('Evaluate retrieval'):
    try:
        rows = evaluate_retrieval()
        st.metric('Hit rate @ 2', f"{sum(r['hit'] for r in rows)/len(rows):.0%}")
        st.dataframe(rows)
    except Exception as exc:
        st.error(f'{type(exc).__name__}: {exc}')
