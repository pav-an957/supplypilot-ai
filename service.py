"""Simulation-only API. Explicit numeric constraints, no order execution."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from workflow import run_reference
import logging
import time
import uuid

app = FastAPI(title='SupplyPilot AI API', version='0.7.0')
log = logging.getLogger('uvicorn.error')

class Warehouse(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True)
    stock: int = Field(ge=0, le=1000000)
    daily_demand: int = Field(ge=0, le=100000)

class PlanningRequest(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True)
    west: Warehouse
    east: Warehouse
    horizon: int = Field(ge=1, le=90)
    budget: int = Field(ge=0, le=100000)

class Action(BaseModel):
    kind: Literal['transfer','purchase']
    source: str
    destination: str
    units: int
    cost: int
    lead_days: int

class PlanningResponse(BaseModel):
    request_id: str
    simulation_only: Literal[True] = True
    status: Literal['pending_approval','manual_review','no_action']
    cost: int
    unmet: dict[str,int]
    actions: list[Action]
    latency_ms: float

@app.get('/health')
def health():
    return {'status':'ok','mode':'simulation'}

@app.post('/v1/plan', response_model=PlanningResponse)
def plan(request: PlanningRequest):
    start = time.perf_counter()
    request_id = str(uuid.uuid4())
    result = run_reference({'West':request.west.stock,'East':request.east.stock}, {'West':request.west.daily_demand,'East':request.east.daily_demand}, request.horizon, request.budget)
    if result['cost'] > request.budget or (request.budget == 0 and result['actions']):
        raise HTTPException(500, 'Planning constraint violated')
    elapsed = round((time.perf_counter()-start)*1000,3)
    log.info('plan request_id=%s status=%s latency_ms=%s', request_id,result['status'],elapsed)
    return PlanningResponse(request_id=request_id,status=result['status'],cost=result['cost'],unmet=result['unmet'],actions=result['actions'],latency_ms=elapsed)
