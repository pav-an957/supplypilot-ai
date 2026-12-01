from dataclasses import dataclass

@dataclass(frozen=True)
class SKU:
    name: str
    stock: int
    daily_demand: int

@dataclass(frozen=True)
class Supplier:
    name: str
    unit_cost: float
    lead_days: int
    capacity: int

def plan(sku: SKU, suppliers: list[Supplier], horizon: int = 30, budget: float = 5000):
    if min(sku.stock, sku.daily_demand, horizon, budget) < 0 or horizon == 0:
        raise ValueError('Invalid planning inputs')
    need = max(0, horizon * sku.daily_demand - sku.stock)
    days = sku.stock / sku.daily_demand if sku.daily_demand else float('inf')
    feasible = [s for s in suppliers if s.capacity >= need and 0 < s.unit_cost and 0 <= s.lead_days <= days and s.lead_days <= horizon and s.unit_cost * need <= budget]
    chosen = min(feasible, key=lambda s: (s.unit_cost, s.lead_days, s.name)) if feasible and need else None
    return {'sku': sku.name, 'required_units': need, 'supplier': chosen.name if chosen else None, 'estimated_cost': round(chosen.unit_cost * need, 2) if chosen else 0, 'status': 'pending_approval' if chosen else ('manual_review' if need else 'no_action')}
