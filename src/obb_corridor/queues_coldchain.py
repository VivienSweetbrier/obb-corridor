"""
Section 07 — Heavy-Tailed `M/G/c` Civic Queues, Cold-Chain Surplus & Asset Decay (`queues_coldchain.py`)
========================================================================================================
License: GNU AGPLv3 | Attestation: probabilistic_structural
External Dependencies: 0 (100% Python 3 Standard Library)

Solves physical infrastructure bottlenecks along the Banjul–Farato–Brikama–Casamance corridor:
  1. Heavy-Tailed M/G/c Queue Capacity & Staffing Solver (`optimize_mgc_civic_queue`):
     Uses the Pollaczek-Khinchine / Allen-Cunneen heavy-tailed approximation (Weibull Cs^2 >= 1)
     to size Banjul-Barra ferry lanes, Brikama clinic triage desks, and Seleti customs booths.
  2. Post-Harvest Cold-Chain Surplus Matcher (`match_coldchain_surplus`):
     Pairs perishable horticulture/fishery supply lots (sorted by shelf-life urgency) with
     buyer demand before spoilage occurs.
  3. Explainable [0, 1000] Linear Asset Decay Scorer (`compute_explainable_asset_decay`):
     Zero-black-box preventive maintenance score for solar batteries, cold rooms, and boreholes.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, List


@dataclass(frozen=True)
class MgcQueueRecommendation:
    facility_name: str
    arrival_rate_per_hr: float
    service_rate_per_channel_hr: float
    service_cv_squared: float
    recommended_channels_c: int
    utilization_rho: float
    expected_wait_minutes: float
    is_heavy_tailed_bursty: bool


def _erlang_c(c: int, traffic_erlangs: float) -> float:
    """Exact Erlang-C delay probability P(Wait > 0) for c channels and offered load a = lambda/mu."""
    rho = traffic_erlangs / c
    if rho >= 1.0:
        return 1.0
    sum_terms = 0.0
    for k in range(c):
        sum_terms += math.exp(k * math.log(max(1e-12, traffic_erlangs)) - math.lgamma(k + 1))
    last_term = math.exp(c * math.log(max(1e-12, traffic_erlangs)) - math.lgamma(c + 1)) * (1.0 / (1.0 - rho))
    return last_term / (sum_terms + last_term)


def optimize_mgc_civic_queue(
    facility_name: str,
    arrival_rate_per_hr: float,
    service_rate_per_channel_hr: float,
    service_cv_squared: float = 2.25,
    max_wait_minutes: float = 15.0,
    max_utilization_rho: float = 0.82,
) -> MgcQueueRecommendation:
    """
    Find minimum active service channels `c*` for non-memoryless M/G/c queues (Allen-Cunneen
    heavy-tailed adjustment: E[Wq]_{M/G/c} ≈ E[Wq]_{M/M/c} * (1 + Cs^2) / 2).
    """
    if arrival_rate_per_hr <= 0 or service_rate_per_channel_hr <= 0:
        raise ValueError("Arrival and service rates must be strictly positive.")
    if service_cv_squared < 0:
        raise ValueError("service_cv_squared must be non-negative.")

    offered_erlangs = arrival_rate_per_hr / service_rate_per_channel_hr
    min_stable_c = int(math.floor(offered_erlangs)) + 1

    for c in range(max(1, min_stable_c), min_stable_c + 200):
        rho = offered_erlangs / c
        if rho > max_utilization_rho:
            continue
        p_wait = _erlang_c(c, offered_erlangs)
        wq_mmc_hours = p_wait / (c * service_rate_per_channel_hr - arrival_rate_per_hr)
        heavy_tail_factor = (1.0 + service_cv_squared) / 2.0
        wq_mgc_minutes = wq_mmc_hours * heavy_tail_factor * 60.0
        if wq_mgc_minutes <= max_wait_minutes:
            return MgcQueueRecommendation(
                facility_name=facility_name,
                arrival_rate_per_hr=round(arrival_rate_per_hr, 3),
                service_rate_per_channel_hr=round(service_rate_per_channel_hr, 3),
                service_cv_squared=round(service_cv_squared, 3),
                recommended_channels_c=c,
                utilization_rho=round(rho, 4),
                expected_wait_minutes=round(wq_mgc_minutes, 2),
                is_heavy_tailed_bursty=service_cv_squared > 1.0,
            )

    raise RuntimeError("Could not satisfy queue wait bound within +200 channels")


def match_coldchain_surplus(
    surplus_lots: List[Dict[str, Any]],
    buyer_demands: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Urgency-first perishable matching (FEFO — First-Expiring, First-Out) for Brikama women's
    horticulture gardens, Tanji/Brufut artisanal fish catches, and Casamance mango/cashew lots.
    """
    available = [
        {
            "lot_id": str(s["lot_id"]),
            "produce_type": str(s["produce_type"]).strip().upper(),
            "kg_remaining": Decimal(str(s["kg"])),
            "hours_until_spoilage": float(s["hours_until_spoilage"]),
            "origin": str(s.get("origin", "Brikama")),
        }
        for s in surplus_lots
    ]
    available.sort(key=lambda x: x["hours_until_spoilage"])

    dispatches: List[Dict[str, str]] = []
    total_matched_kg = Decimal("0")

    for req in buyer_demands:
        buyer = str(req["buyer_name"])
        target_type = str(req["produce_type"]).strip().upper()
        needed = Decimal(str(req["kg_needed"]))

        for lot in available:
            if needed <= Decimal("0"):
                break
            if lot["produce_type"] == target_type and lot["kg_remaining"] > Decimal("0"):
                allocated = min(needed, lot["kg_remaining"])
                lot["kg_remaining"] -= allocated
                needed -= allocated
                total_matched_kg += allocated
                dispatches.append({
                    "lot_id": lot["lot_id"],
                    "origin": lot["origin"],
                    "buyer_name": buyer,
                    "produce_type": target_type,
                    "allocated_kg": str(allocated),
                })

    unmatched_kg = sum(lot["kg_remaining"] for lot in available)
    return {
        "dispatches": dispatches,
        "total_matched_kg": str(total_matched_kg),
        "unmatched_cold_buffer_kg": str(unmatched_kg),
    }


def compute_explainable_asset_decay(
    asset_id: str,
    voltage_sag_events_30d: int,
    thermal_excursion_hours_30d: float,
    days_past_preventive_service: int,
    w_voltage: float = 18.0,
    w_thermal: float = 12.5,
    w_service: float = 6.0,
) -> Dict[str, Any]:
    """
    Explainable Scoring Heuristics Mandate (from SharecropperDecay):
    Bounded [0, 1000] linear additive health decay score — ZERO black-box neural weights.
    """
    v_term = max(0.0, float(voltage_sag_events_30d) * w_voltage)
    t_term = max(0.0, float(thermal_excursion_hours_30d) * w_thermal)
    s_term = max(0.0, float(days_past_preventive_service) * w_service)
    raw_score = v_term + t_term + s_term
    score = int(min(1000, round(raw_score)))

    if score >= 650:
        band = "CRITICAL_DISPATCH_TECHNICIAN"
    elif score >= 300:
        band = "WARNING_SCHEDULE_SERVICE"
    else:
        band = "HEALTHY_OPERATIONAL"

    return {
        "asset_id": asset_id,
        "decay_score_0_1000": score,
        "status_band": band,
        "attribution": {
            "voltage_sag_points": round(v_term, 1),
            "thermal_excursion_points": round(t_term, 1),
            "overdue_service_points": round(s_term, 1),
        },
    }
