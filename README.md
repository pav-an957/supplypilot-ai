# SupplyPilot AI

A local, simulation-only supply chain decision-support prototype using Python, LLM intent extraction, deterministic planning, semantic retrieval and REST APIs. Built as a portfolio learning project using AI-assisted development and synthetic data.

## Architecture

```mermaid
flowchart TD
  A[Planning request] --> B[LLM intent extraction]
  B --> C[Pydantic schema validation]
  C --> D[Single SKU planner]
  E[Explicit numeric constraints] --> F[FastAPI]
  F --> G[Multi-warehouse reference workflow]
  G --> H[Simulation proposal]
  D --> H
  H --> I[Human review]
  J[Executive dashboard] --> F
  K[Policy question] --> L[MiniLM semantic retrieval]
  L --> M[Local Qwen answer and source evidence]
```

The RAG knowledge lab is advisory and separate from the transaction planning path. The API accepts explicit numeric constraints rather than LLM-generated budgets.

## Run locally (Windows PowerShell)

Activate your existing virtual environment, then install dependencies from the repository requirements files. For the API and dashboard:

```powershell
python -m pip install -r requirements.txt
python -m pip install -r requirements-api.txt
python -m pip install requests
python -m uvicorn service:app --host 127.0.0.1 --port 8000
```

In a second terminal with the same virtual environment active:

```powershell
python -m streamlit run executive_dashboard.py --server.port 8502
```

Open http://localhost:8502 for the dashboard and http://localhost:8000/docs for Swagger. The original prototype is `app.py`; `model_lab.py` runs intent benchmarks and `rag_app.py` runs the knowledge lab. Local model features require their additional dependencies and model downloads.

## Observed development results

| Configuration | Exact match | Cases |
|---|---:|---:|
| Fixed mock fixture | 20% | 1/5 |
| Qwen2.5-0.5B-Instruct, initial parser | 0% | 0/5 |
| After Markdown fence handling | 80% | 4/5 |
| After prompt revision | 100% | 5/5 |

These are five synthetic development cases reused during tuning, not held-out evaluation. Final observed mean latency was 7.06 s including initial model loading. The local knowledge lab ranked procurement.md first for a zero-budget question (cosine similarity 0.558), but the generated explanation contained an unsupported claim.

The default API scenario returned HTTP 200, $1,100 estimated cost, zero aggregate unmet units and pending approval. Proposed actions: transfer 200 units East to West ($200), purchase 150 units from Beacon ($900).

## Testing and limitations

Run `python -m pytest -q`. GitHub Actions and Docker configuration are included; verify their results before claiming successful builds. Cloud LLM providers have not been verified here. No real orders, authentication, production deployment or guaranteed policy compliance. Aggregate planning can miss interim stockouts. Broader held-out evaluation, independent intent guardrails and answer grounding remain future work.

Never commit API keys, `.env`, virtual environments, model weights or local databases.
## Executive Control Tower

![SupplyPilot AI Control Tower](screenshots/control-tower.png)
