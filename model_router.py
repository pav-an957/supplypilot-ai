"""Explicit provider routing; no silent fallback or invented model metrics."""
import os
from functools import lru_cache
from agent import Intent, PROMPT, run_agent, SUPPLIERS
from planner import SKU, plan
import time

@lru_cache(maxsize=1)
def load_local(model):
    from transformers import AutoTokenizer, AutoModelForCausalLM
    return AutoTokenizer.from_pretrained(model), AutoModelForCausalLM.from_pretrained(model)

def local_generate(request, model):
    import torch
    tokenizer, network = load_local(model)
    prompt = tokenizer.apply_chat_template([{'role':'system','content':PROMPT},{'role':'user','content':request}], tokenize=False, add_generation_prompt=True)
    inputs = tokenizer(prompt, return_tensors='pt')
    with torch.inference_mode():
        output = network.generate(**inputs, max_new_tokens=100, do_sample=False)
    n = inputs['input_ids'].shape[1]
    return tokenizer.decode(output[0,n:], skip_special_tokens=True), int(output.shape[1])

def route(request, stock, demand, provider='mock', model=None, local_runner=local_generate):
    if provider == 'auto':
        provider = os.getenv('SUPPLYPILOT_PROVIDER','mock')
        if provider == 'auto': raise ValueError('Invalid auto provider')
    if provider != 'huggingface':
        return run_agent(request,stock,demand,provider,model)
    model = model or 'Qwen/Qwen2.5-0.5B-Instruct'
    start=time.perf_counter()
    raw,tokens=local_runner(request,model)
    raw = raw.strip()

    if raw.startswith("```json") and raw.endswith("```"):
        raw = raw[7:-3].strip()
    elif raw.startswith("```") and raw.endswith("```"):
        raw = raw[3:-3].strip()

    intent = Intent.model_validate_json(raw)
    return {'intent':intent.model_dump(),'proposal':plan(SKU('SKU-001',stock,demand),SUPPLIERS,intent.horizon,intent.budget),'trace':{'provider':provider,'model':model,'tokens':tokens,'latency_ms':round((time.perf_counter()-start)*1000,2)}}
