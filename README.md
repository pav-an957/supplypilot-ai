# SupplyPilot AI

### AI-Powered Supply Chain Intelligence & Decision Support Platform

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Orchestration-green)
![Hugging Face](https://img.shields.io/badge/HuggingFace-Transformers-yellow)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Tests](https://img.shields.io/badge/Local_Tests-27_Passed-brightgreen)

## Live Demo

- [Launch SupplyPilot AI](https://supplypilot-ai-7vj9cxpzyrdmyhyusy2wcg.streamlit.app/)
- [Backend API](https://supplypilot-ai.onrender.com)
- [Swagger API Documentation](https://supplypilot-ai.onrender.com/docs)

## Overview

SupplyPilot AI is a cloud-hosted supply chain
decision-support prototype that combines large language
models, deterministic inventory planning, graph-based
workflow orchestration, retrieval-augmented generation
(RAG), and model evaluation.

The platform demonstrates how AI-assisted decision systems
can translate natural language requests into structured
planning constraints, evaluate inventory requirements,
recommend warehouse transfers and supplier purchases,
retrieve relevant operational policies, and support
human-in-the-loop approval.

Built as an AI-assisted engineering portfolio project,
SupplyPilot AI uses synthetic data and simulated operations.

## Executive Control Tower

![SupplyPilot AI Control Tower](screenshots/control-tower.png)

## Business Problem

Supply chain teams must balance inventory availability,
procurement costs, supplier lead times, warehouse capacity,
and operational constraints.

SupplyPilot AI explores how intelligent decision-support
systems can address these challenges through:

- Inventory replenishment planning
- Budget-constrained procurement
- Multi-warehouse inventory redistribution
- Supplier selection and cost evaluation
- Natural language intent extraction
- Operational policy retrieval
- Human approval of simulated recommendations
- Model performance benchmarking

## Platform Modules

| Module | Capabilities |
|---|---|
| Control Tower | Executive KPIs, budget utilization, inventory visualization and API-driven simulations |
| AI Planner | Natural language intent extraction, structured validation and replenishment proposals |
| Operations Center | LangGraph orchestration, warehouse transfers, supplier purchases and node-level traces |
| Model Lab | Benchmarking of mock, Hugging Face, OpenAI and Anthropic providers |
| Knowledge Lab | Semantic retrieval, local Qwen generation and supporting policy evidence |
| Evaluation Lab | Exact-match evaluation, latency measurement and case-level diagnostics |

## System Architecture

```mermaid
flowchart TD
    U[User] --> UI[Streamlit Multipage Platform]

    UI --> CT[Control Tower]
    UI --> AP[AI Planner]
    UI --> OC[Operations Center]
    UI --> ML[Model Lab]
    UI --> KL[Knowledge Lab]
    UI --> EL[Evaluation Lab]

    CT --> API[FastAPI REST Service]
    API --> WF[Multi-Warehouse Reference Workflow]

    AP --> LLM[LLM Intent Extraction]
    LLM --> PV[Pydantic Validation]
    PV --> SP[Single-SKU Planner]

    OC --> LG[LangGraph Orchestration]
    LG --> D[Demand Analysis]
    D --> T[Warehouse Transfer]
    T --> P[Supplier Purchase]
    P --> V[Constraint Validation]

    WF --> R[Simulation Proposal]
    SP --> R
    V --> R
    R --> H[Human Approval]

    KL --> SR[MiniLM Semantic Retrieval]
    SR --> KB[Synthetic Policy Documents]
    SR --> Q[Local Qwen Generation]
    Q --> E[Answer and Source Evidence]

    ML --> EV[Evaluation Framework]
    EL --> EV
    EV --> DB[SQLite Evaluation Records]
```

The RAG knowledge system is advisory and separate from
the transaction planning path. The REST API accepts
explicit numeric constraints rather than LLM-generated
budgets.

## AI Engineering Capabilities

### 1. LLM Integration and Structured Outputs

- Natural language planning requests
- Structured intent extraction
- Pydantic schema validation
- JSON parsing and Markdown fence handling
- Prompt engineering and iterative optimization
- OpenAI and Anthropic provider integrations
- Local Hugging Face model inference
- Deterministic mock baseline

### 2. Graph-Based Workflow Orchestration

LangGraph coordinates deterministic planning nodes:

1. Demand analysis
2. Warehouse transfer planning
3. Supplier purchase planning
4. Constraint validation

The workflow exposes node-level execution latency
and supports session-based human approval.

These nodes are deterministic functions, not independent
autonomous LLM agents.

### 3. Retrieval-Augmented Generation

The Knowledge Lab implements:

- Synthetic policy document ingestion
- Sentence-transformer embeddings
- MiniLM semantic retrieval
- Cosine similarity ranking
- Top-k document retrieval
- Local Qwen answer generation
- Supporting source evidence
- Retrieval evaluation using Hit@2

Generated answers remain advisory and require review.

### 4. Model Evaluation and Observability

- Exact-match intent evaluation
- Case-level expected and actual outputs
- Execution latency measurement
- Token usage reporting when available
- Provider error tracking
- SQLite evaluation records
- Workflow node traces

### 5. Human-in-the-Loop Decision Support

Planning proposals require explicit human review.

Approval is session-based and does not transmit real
purchase orders, execute financial transactions, or
persist operational approvals.

## Technology Stack

| Layer | Technologies |
|---|---|
| Programming | Python |
| Frontend | Streamlit |
| Backend | FastAPI, Uvicorn, REST APIs |
| Workflow orchestration | LangGraph |
| LLM integration | OpenAI SDK, Anthropic SDK |
| Local inference | Hugging Face Transformers, PyTorch, Qwen2.5 |
| Semantic retrieval | Sentence Transformers, MiniLM, NumPy |
| Data processing | Pandas, NumPy |
| Validation | Pydantic |
| Evaluation storage | SQLite |
| Testing | Pytest |
| Containerization | Docker configuration |
| CI configuration | GitHub Actions |
| Frontend hosting | Streamlit Community Cloud |
| Backend hosting | Render |
| Version control | Git, GitHub |

## Observed Development Results

### LLM Intent Extraction

| Configuration | Exact Match | Passed |
|---|---:|---:|
| Fixed mock fixture | 20% | 1/5 |
| Qwen2.5-0.5B-Instruct: initial parser | 0% | 0/5 |
| After Markdown fence handling | 80% | 4/5 |
| After prompt revision | 100% | 5/5 |

The final local-model benchmark recorded a mean
latency of 7.06 seconds, including initial model loading.

These five synthetic development cases were reused
during tuning. Results do not represent independent
held-out evaluation or production accuracy.

Live OpenAI evaluation was attempted but could not
complete because API credits were unavailable.
Cloud-provider performance remains unverified.

### RAG Retrieval Evaluation

| Metric | Observed Result |
|---|---:|
| Hit Rate @ 2 | 100% |
| Successful retrieval cases | 4/4 |
| Procurement policy similarity score | 0.558 |

The expected source document appeared among the top
two retrieved documents for all four synthetic questions.

Retrieval success does not guarantee generated-answer
correctness or grounding.

### Automated Testing

| Metric | Result |
|---|---:|
| Local automated tests passed | 27 |
| Failed tests | 0 |
| Observed execution time | 0.48 seconds |

## Example Supply Chain Simulation

### Input Constraints

| Parameter | Value |
|---|---:|
| Planning horizon | 30 days |
| Available budget | $5,000 |
| West warehouse inventory | 250 units |
| West daily demand | 20 units |
| East warehouse inventory | 500 units |
| East daily demand | 10 units |

### Proposed Actions

| Action | Source | Destination | Units | Cost |
|---|---|---|---:|---:|
| Transfer | East | West | 200 | $200 |
| Purchase | Beacon | West | 150 | $900 |

### Simulation Results

| KPI | Result |
|---|---:|
| Estimated cost | $1,100 |
| Remaining budget | $3,900 |
| Budget utilization | 22% |
| Reported aggregate unmet demand | 0 units |
| Proposed actions | 2 |
| Approval status | Pending approval |

The simulation reports aggregate planning feasibility.
It does not guarantee that interim stockouts are avoided
throughout the planning horizon.

## Repository Structure

```text
supplypilot-ai/
├── main.py
├── app.py
├── advanced_app.py
├── executive_dashboard.py
├── agent.py
├── planner.py
├── graph_engine.py
├── workflow.py
├── service.py
├── model_lab.py
├── model_router.py
├── rag_app.py
├── rag_engine.py
├── evaluation_app.py
├── evaluate.py
├── requirements.txt
├── requirements-api.txt
├── requirements-local.txt
├── requirements-rag.txt
├── screenshots/
│   └── control-tower.png
├── .github/
│   └── workflows/
│       └── api-ci.yml
└── README.md
```

## Local Installation

### 1. Clone the repository

```powershell
git clone https://github.com/pav-an957/supplypilot-ai.git
cd supplypilot-ai
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Start the FastAPI backend

```powershell
.\.venv\Scripts\python.exe -m uvicorn service:app --host 127.0.0.1 --port 8000
```

### 5. Launch the unified Streamlit application

Open a second terminal:

```powershell
.\.venv\Scripts\python.exe -m streamlit run main.py --server.port 8502
```

### 6. Access the application

- Streamlit: http://localhost:8502
- API documentation: http://localhost:8000/docs

Local model features may require downloading model weights
during the first execution.

## Environment Configuration

Optional environment variables:

```env
API_URL=http://127.0.0.1:8000
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
```

Cloud-provider API keys are optional for mock-mode
demonstrations and local-model workflows.

Never commit API keys, environment files, virtual
environments, model weights or local databases.

## Cloud Deployment

The application uses a separated frontend and backend
deployment architecture.

```mermaid
flowchart LR
    U[Browser] --> S[Streamlit Community Cloud]
    S --> R[Render FastAPI Backend]
    R --> P[Deterministic Planning Engine]
    S --> L[Local Model Inference]
    S --> K[Semantic Knowledge Retrieval]
```

- Frontend entry point: `main.py`
- Backend entry point: `service:app`
- API communication through HTTPS
- Runtime configuration through environment variables
  and Streamlit Secrets

The cloud deployment is a public portfolio demonstration,
not a production enterprise service.

## Testing

Run the automated test suite:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Check dependency consistency:

```powershell
.\.venv\Scripts\python.exe -m pip check
```

GitHub Actions and Docker configurations are included.
Successful CI execution and container builds should be
verified independently before making build-status claims.

## Current Limitations

- Synthetic data and single-SKU planning scenarios
- Limited development evaluation datasets
- No real purchase-order execution
- No production authentication or authorization
- Session-only operational approvals
- Aggregate planning may miss interim stockouts
- Generated policy answers require grounding verification
- Cloud LLM performance remains unverified
- Cloud hosting may experience cold starts

## Future Enhancements

- Multi-SKU inventory optimization
- Time-phased inventory and stockout forecasting
- Demand forecasting with historical time-series data
- Expanded held-out LLM evaluation datasets
- Independent intent validation and safety guardrails
- Automated answer-grounding evaluation
- Persistent approval and audit workflows
- Role-based access control
- Production monitoring and observability
- ERP and warehouse management system integrations

## Author

**Pavan Bulla**

AI Engineering | Data Science | Data Engineering |
Applied Analytics

- [LinkedIn](https://www.linkedin.com/in/pbsa957/)
- [GitHub](https://github.com/pav-an957)

## Disclaimer

SupplyPilot AI is an educational and engineering portfolio
project developed using AI-assisted development.
All inventory, suppliers, policies and procurement
scenarios are synthetic.

The platform demonstrates decision-support capabilities
and does not execute real-world supply chain operations.