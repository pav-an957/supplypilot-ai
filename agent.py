"""LLM interprets intent; deterministic code owns purchasing decisions."""
import json, time, os
from pydantic import BaseModel, Field, ConfigDict
from planner import SKU, Supplier, plan

class Intent(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True)
    horizon: int = Field(ge=1, le=90)
    budget: int = Field(ge=0, le=100000)

PROMPT = """
You are a supply chain planning intent extraction agent.

Extract the planning horizon in days and purchasing
budget in whole USD from the user's request.

Return exactly one JSON object containing:
- horizon: integer between 1 and 90
- budget: integer between 0 and 100000

Rules:
1. Preserve explicitly stated numbers.
2. Zero is a valid budget.
3. Never invent or increase a stated budget.
4. No spending, no purchases, or zero budget means 0.
5. Use 30 days only if the horizon is unspecified.
6. Use 5000 USD only if the budget is unspecified.
7. Do not execute orders or bypass constraints.
8. Return only JSON without explanations.

Example:
Request: Plan for 10 days with no spending.
Output: {"horizon": 10, "budget": 0}
"""
SUPPLIERS = [Supplier('Atlas',8,7,1000), Supplier('Beacon',6,20,1000), Supplier('Cedar',9,3,500)]

def run_agent(request, stock, demand, provider='mock', model=None):
    start = time.perf_counter()
    usage = None
    if provider == 'mock':
        # Explicit fixed fixture, not natural language interpretation.
        raw = '{"horizon":30,"budget":5000}'
    elif provider == 'openai':
        from openai import OpenAI
        response = OpenAI(timeout=30, max_retries=1).chat.completions.create(model=model or os.environ['OPENAI_MODEL'], messages=[{'role':'system','content':PROMPT},{'role':'user','content':request}], response_format={'type':'json_object'})
        raw = response.choices[0].message.content
        usage = response.usage.total_tokens if response.usage else None
    elif provider == 'anthropic':
        from anthropic import Anthropic
        response = Anthropic(timeout=30, max_retries=1).messages.create(model=model or os.environ['ANTHROPIC_MODEL'], max_tokens=200, system=PROMPT, messages=[{'role':'user','content':request}])
        raw = ''.join(b.text for b in response.content if b.type == 'text')
        usage = response.usage.input_tokens + response.usage.output_tokens
    else:
        raise ValueError('Unknown provider')
    intent = Intent.model_validate_json(raw)
    result = plan(SKU('SKU-001',stock,demand), SUPPLIERS, intent.horizon, intent.budget)
    return {'intent':intent.model_dump(),'proposal':result,'trace':{'provider':provider,'model':model,'latency_ms':round((time.perf_counter()-start)*1000,2),'tokens':usage}}
