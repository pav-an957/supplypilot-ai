# SupplyPilot AI
Portfolio prototype for supply chain planning with synthetic data. The LLM extracts a bounded planning intent; deterministic code selects a feasible supplier. No live transactions.

## Run
Install `requirements.txt`, then run `python -m pytest -q` and `python -m streamlit run app.py`. Mock mode uses a fixed 30-day/$5000 fixture, not an LLM. For live mode copy `.env.example` to `.env`, set the relevant API key, and enter a valid model ID in the dashboard. Never commit `.env`.

## Scope
OpenAI and Anthropic adapters, Pydantic validation, deterministic supplier selection, per-call latency and token metadata, session-only simulated approval. Live API calls require separate verification. Multi-agent graph, persistent traces, model evaluations and deployment remain future work.
