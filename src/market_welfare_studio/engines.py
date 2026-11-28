"""Analytical engines bundled in Market & Welfare Studio.

Every engine is deterministic, offline and auditable.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any

def engine_elasticity_lab(data: dict[str, Any]) -> dict[str, Any]:
    """Estimate demand elasticity, classify responsiveness and suggest pricing moves."""
    prices = data["prices"]
    quantities = data["quantities"]
    if len(prices) != len(quantities) or len(prices) < 2:
        raise ValueError("prices and quantities need the same length of at least 2")
    lp = [math.log(float(p)) for p in prices]
    lq = [math.log(float(q)) for q in quantities]
    mx, my = statistics.fmean(lp), statistics.fmean(lq)
    den = sum((x - mx) ** 2 for x in lp)
    if den == 0:
        raise ValueError("prices show no variation")
    slope = sum((x - mx) * (y - my) for x, y in zip(lp, lq)) / den
    return {
        "elasticity": round(slope, 4),
        "classification": "elastic" if abs(slope) > 1 else "inelastic",
        "direction": "normal" if slope < 0 else "unusual",
        "suggested_markup": round(-1 / slope, 4) if slope < 0 else None,
        "observations": len(prices),
    }

def insight_elasticity_lab(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    e = result["elasticity"]
    if result["classification"] == "elastic":
        return f"AI analyst: demand is elastic ({e}); a price rise is likely to reduce total revenue."
    return f"AI analyst: demand is inelastic ({e}); volume is relatively insensitive to price."

def engine_market_structure(data: dict[str, Any]) -> dict[str, Any]:
    """Concentration ratios, HHI and competition screening."""
    shares = [float(v) for v in data["shares"]]
    total = sum(shares)
    if total <= 0:
        raise ValueError("shares must sum to a positive number")
    norm = [s / total for s in shares]
    hhi = sum(s * s for s in norm) * 10000
    cr4 = sum(sorted(norm, reverse=True)[:4]) * 100
    classification = "highly concentrated" if hhi > 2500 else "moderately concentrated" if hhi > 1500 else "competitive"
    return {"hhi": round(hhi, 1), "cr4_pct": round(cr4, 2), "classification": classification,
            "firms": len(shares)}

def insight_market_structure(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: the market is {result['classification']} (HHI {result['hhi']}, "
            f"CR4 {result['cr4_pct']}%).")

def engine_welfare_economics(data: dict[str, Any]) -> dict[str, Any]:
    """Equilibrium, surplus and deadweight loss from a tax or price floor."""
    intercept = float(data["demand_intercept"])
    demand_slope = float(data["demand_slope"])
    supply_slope = float(data["supply_slope"])
    tax = float(data.get("tax", 0.0))
    equilibrium_q = intercept / (demand_slope + supply_slope)
    price = supply_slope * equilibrium_q
    consumer = 0.5 * (intercept - price) * equilibrium_q
    producer = 0.5 * price * equilibrium_q
    qt = (intercept - tax) / (demand_slope + supply_slope)
    dwl = 0.5 * tax * (equilibrium_q - qt)
    return {"equilibrium_qty": round(equilibrium_q, 3), "equilibrium_price": round(price, 3),
            "consumer_surplus": round(consumer, 3), "producer_surplus": round(producer, 3),
            "deadweight_loss": round(dwl, 3)}

def insight_welfare_economics(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: the policy creates a deadweight loss of "
            f"{result['deadweight_loss']}.")

def engine_trade_gravity(data: dict[str, Any]) -> dict[str, Any]:
    """Estimate distance and income elasticities in a gravity model of trade."""
    rows = data["flows"]
    xs = [[math.log(float(r["income_i"])), math.log(float(r["income_j"])), math.log(float(r["distance"]))]
          for r in rows]
    ys = [math.log(float(r["trade"])) for r in rows]
    n = len(xs)
    if n < 4:
        raise ValueError("at least four trade flows are required")
    means = [statistics.fmean(col) for col in zip(*xs)]
    my = statistics.fmean(ys)
    betas = []
    for k in range(3):
        num = sum((row[k] - means[k]) * (ys[i] - my) for i, row in enumerate(xs))
        den = sum((row[k] - means[k]) ** 2 for row in xs)
        betas.append(num / den if den else 0.0)
    return {"income_i_elasticity": round(betas[0], 4), "income_j_elasticity": round(betas[1], 4),
            "distance_elasticity": round(betas[2], 4), "n": n}

def insight_trade_gravity(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: trade falls about {abs(result['distance_elasticity']):.1%} "
            f"for each 1% increase in distance.")

def engine_input_output(data: dict[str, Any]) -> dict[str, Any]:
    """Leontief inverse and output multipliers for a two-sector economy."""
    matrix = data["technical_coefficients"]
    final_demand = [float(v) for v in data["final_demand"]]
    a = float(matrix["a11"]); b = float(matrix["a12"])
    c = float(matrix["a21"]); d = float(matrix["a22"])
    det = (1 - a) * (1 - d) - b * c
    if det == 0:
        raise ValueError("the Leontief matrix is singular")
    inv = [[(1 - d) / det, b / det], [c / det, (1 - a) / det]]
    output = [sum(inv[i][j] * final_demand[j] for j in range(2)) for i in range(2)]
    return {"leontief_inverse": [[round(v, 4) for v in row] for row in inv],
            "required_output": [round(v, 3) for v in output],
            "total_output": round(sum(output), 3)}

def insight_input_output(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: final demand requires {result['total_output']} units of gross output "
            f"once indirect requirements are included.")

ENGINES: dict[str, dict[str, Any]] = {
    "elasticity_lab": {"title": 'Elasticity Lab', "desc": 'Estimate demand elasticity, classify responsiveness and suggest pricing moves.', "analyze": engine_elasticity_lab, "insight": insight_elasticity_lab, "sample": {'prices': [10, 12, 14, 16, 18], 'quantities': [100, 88, 75, 62, 50]}},
    "market_structure": {"title": 'Market Structure', "desc": 'Concentration ratios, HHI and competition screening.', "analyze": engine_market_structure, "insight": insight_market_structure, "sample": {'shares': [40, 25, 15, 10, 10]}},
    "welfare_economics": {"title": 'Welfare Economics', "desc": 'Equilibrium, surplus and deadweight loss from a tax or price floor.', "analyze": engine_welfare_economics, "insight": insight_welfare_economics, "sample": {'demand_intercept': 100, 'demand_slope': 2, 'supply_slope': 1, 'tax': 10}},
    "trade_gravity": {"title": 'Trade Gravity', "desc": 'Estimate distance and income elasticities in a gravity model of trade.', "analyze": engine_trade_gravity, "insight": insight_trade_gravity, "sample": {'flows': [{'income_i': 1000, 'income_j': 800, 'distance': 100, 'trade': 50}, {'income_i': 1200, 'income_j': 900, 'distance': 200, 'trade': 40}, {'income_i': 1400, 'income_j': 1000, 'distance': 300, 'trade': 35}, {'income_i': 1600, 'income_j': 1100, 'distance': 400, 'trade': 30}]}},
    "input_output": {"title": 'Input Output', "desc": 'Leontief inverse and output multipliers for a two-sector economy.', "analyze": engine_input_output, "insight": insight_input_output, "sample": {'technical_coefficients': {'a11': 0.2, 'a12': 0.3, 'a21': 0.1, 'a22': 0.2}, 'final_demand': [100, 80]}},
}
