# Phase 7: simulation API
Install requirements-api.txt, then run `python -m uvicorn service:app --host 127.0.0.1 --port 8000`.
Open http://localhost:8000/docs. POST /v1/plan accepts explicit numeric inputs and calls the existing deterministic reference workflow. No LLM or RAG is called; no orders are executed. This intentionally keeps budgets independent of model output. Health is a liveness check only. No authentication; local demo only.
Run `python -m pytest tests/test_service.py -q`.
Docker: `docker build -f Dockerfile.api -t supplypilot-api .` then `docker run --rm -p 127.0.0.1:8000:8000 supplypilot-api`.
GitHub Actions tests the API and builds the image, but does not deploy it or run the entire ML suite.
