"""
Section 06 — Topological `SevereAudit` (`2Cob` Cycle Genus), Grant Radar & Broker Shield (`severe_audit.py`)
============================================================================================================
License: GNU AGPLv3 | Attestation: probabilistic_structural
External Dependencies: 0 (100% Python 3 Standard Library)

Gives Gambian SMEs, university innovation pods (USET / UniPod), and diaspora co-investors
institutional-grade mathematical auditability without Big-4 consulting fees:
  1. Anti-Jansenist Cycle Genus (`audit_ledger_wash_cycles`): Computes exact graph cycle genus
     beta_1 = |E| - |V| + |C| and detects directed round-trip wash invoicing (A -> B -> C -> A)
     even when net point balances equal 0.00 GMD.
  2. Gambia, ECOWAS & Sixth-Region Diaspora Grant Radar (`GAMBIA_CORRIDOR_GRANTS` + matcher):
     Pre-loaded registry of MoHERST SIE Fund, NRIF, UNDP UniPod/Timbuktoo, WIDU.africa, GIEPA,
     BNYEF, and USADF grassroots windows.
  3. Intermediary / Broker Fraud Shield (`score_intermediary_anomalies`): Benjamini-Hochberg
     FDR-controlled Poisson tail scorer auditing visa/recruitment/customs brokers (zero youth PII).
"""

from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, List, Set, Tuple

from .spine import canonical_sha256, enforce_zero_pii_floor


@dataclass(frozen=True)
class WashFlowAuditCertificate:
    certificate_id: str
    entity_count: int
    transfer_edge_count: int
    connected_components: int
    undirected_betti_1_genus: int
    directed_wash_cycles_found: int
    cycle_witnesses: Tuple[Tuple[str, ...], ...]
    audit_passed_clean: bool
    certificate_sha256: str


def _count_undirected_components(vertices: Set[str], edges: List[Tuple[str, str]]) -> int:
    if not vertices:
        return 0
    adj: Dict[str, Set[str]] = defaultdict(set)
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    visited: Set[str] = set()
    comps = 0
    for start in vertices:
        if start not in visited:
            comps += 1
            stack = [start]
            visited.add(start)
            while stack:
                cur = stack.pop()
                for nxt in adj[cur]:
                    if nxt not in visited:
                        visited.add(nxt)
                        stack.append(nxt)
    return comps


def _find_directed_cycles(vertices: Set[str], directed_edges: List[Tuple[str, str]], max_cycles: int = 10) -> List[Tuple[str, ...]]:
    adj: Dict[str, List[str]] = defaultdict(list)
    for u, v in directed_edges:
        adj[u].append(v)

    ordered = sorted(vertices)
    seen_canonical: Set[Tuple[str, ...]] = set()
    cycles: List[Tuple[str, ...]] = []

    def dfs(start: str, cur: str, path: List[str], on_path: Set[str]) -> None:
        if len(cycles) >= max_cycles:
            return
        for nxt in adj.get(cur, []):
            if nxt == start:
                cyc = tuple(path + [start])
                ring = path[:]
                min_idx = min(range(len(ring)), key=lambda i: ring[i])
                canon = tuple(ring[min_idx:] + ring[:min_idx])
                if canon not in seen_canonical:
                    seen_canonical.add(canon)
                    cycles.append(cyc)
            elif nxt not in on_path and nxt > start and len(path) < 8:
                on_path.add(nxt)
                dfs(start, nxt, path + [nxt], on_path)
                on_path.remove(nxt)

    for v in ordered:
        dfs(v, v, [v], {v})
        if len(cycles) >= max_cycles:
            break

    return cycles


def audit_ledger_wash_cycles(transfers: List[Dict[str, Any]]) -> WashFlowAuditCertificate:
    """
    Topological Donor & Grant Audit (`SevereAudit` Stage 3):
    Detects circular round-trip fund diversion (e.g., A -> B -> C -> A) where every point balance
    nets to 0.00 yet topological cycle genus > 0.
    Each transfer dict requires: {'sender': str, 'receiver': str, 'amount_gmd': str | Decimal}.
    """
    enforce_zero_pii_floor(transfers)
    vertices: Set[str] = set()
    directed_edges: List[Tuple[str, str]] = []

    for tx in transfers:
        u = str(tx["sender"]).strip()
        v = str(tx["receiver"]).strip()
        amt = Decimal(str(tx["amount_gmd"]))
        if amt <= Decimal("0"):
            raise ValueError("Transfer amount_gmd must be positive")
        vertices.add(u)
        vertices.add(v)
        directed_edges.append((u, v))

    v_count = len(vertices)
    e_count = len(directed_edges)
    c_count = _count_undirected_components(vertices, directed_edges)
    betti_1 = max(0, e_count - v_count + c_count)
    directed_cycles = _find_directed_cycles(vertices, directed_edges)
    passed = len(directed_cycles) == 0

    body = {
        "entity_count": v_count,
        "transfer_edge_count": e_count,
        "connected_components": c_count,
        "undirected_betti_1_genus": betti_1,
        "directed_wash_cycles_found": len(directed_cycles),
        "cycle_witnesses": [list(c) for c in directed_cycles],
        "audit_passed_clean": passed,
    }
    digest = canonical_sha256(body)
    return WashFlowAuditCertificate(
        certificate_id=f"SAUD-{digest[:10].upper()}",
        entity_count=v_count,
        transfer_edge_count=e_count,
        connected_components=c_count,
        undirected_betti_1_genus=betti_1,
        directed_wash_cycles_found=len(directed_cycles),
        cycle_witnesses=tuple(directed_cycles),
        audit_passed_clean=passed,
        certificate_sha256=digest,
    )


GAMBIA_CORRIDOR_GRANTS: Tuple[Dict[str, Any], ...] = (
    {
        "code": "MOHERST_SIE_W1",
        "name": "MoHERST Skills Innovation & Entrepreneurship (SIE) Fund — Window 1",
        "sponsor": "Ministry of Higher Education, Research, Science & Technology + World Bank",
        "typical_range_usd": "50000-250000",
        "requires_tin": True,
        "requires_academic_partner": True,
        "requires_eu_diaspora": False,
        "sectors": ("ai_infrastructure", "tvet_lab", "engineering", "ict", "solar", "cold_chain"),
        "corridor_fit": "Partner with USET Brikama for West Coast Region Sovereign AI & Co-op Lab",
    },
    {
        "code": "MOHERST_SIE_W3",
        "name": "MoHERST SIE Fund — Window 3 Competitive Youth Startup Grant",
        "sponsor": "MoHERST (The Gambia)",
        "typical_range_usd": "5000-35000",
        "requires_tin": True,
        "requires_academic_partner": False,
        "requires_eu_diaspora": False,
        "sectors": ("ict", "solar", "agritech", "cold_chain", "ai_infrastructure"),
        "corridor_fit": "Equipment acquisition & operational launch for Farato/Brikama youth-led SMEs",
    },
    {
        "code": "NRIF_INNOVATION",
        "name": "National Research & Innovation Fund (NRIF) — Innovation & Systems Windows",
        "sponsor": "NRIF Gambia (nrif.gm)",
        "typical_range_usd": "10000-75000",
        "requires_tin": True,
        "requires_academic_partner": False,
        "requires_eu_diaspora": False,
        "sectors": ("ai_infrastructure", "research_systems", "ict", "agritech"),
        "corridor_fit": "Market-ready sovereign AI & cross-border bookkeeping hub in Brikama",
    },
    {
        "code": "UNDP_UNIPOD_TIMBUKTOO",
        "name": "UNDP Gambia UniPod & Timbuktoo Ecosystem Track (USET Brikama)",
        "sponsor": "UNDP Gambia + MoHERST + USET",
        "typical_range_usd": "5000-100000",
        "requires_tin": True,
        "requires_academic_partner": True,
        "requires_eu_diaspora": False,
        "sectors": ("prototyping", "solar", "cold_chain", "ai_infrastructure", "hardware"),
        "corridor_fit": "Oracle_Pi PAYGO solar cold-room & voice receipt prototyping at USET Brikama",
    },
    {
        "code": "WIDU_AFRICA_GAMBIA",
        "name": "WIDU.africa Co-Financing Grant & Coaching (The Gambia)",
        "sponsor": "GIZ + European Union + Diaspora Co-Sponsor (EU/CH/NO)",
        "typical_range_usd": "3200-5500",
        "requires_tin": False,
        "requires_academic_partner": False,
        "requires_eu_diaspora": True,
        "sectors": ("solar", "construction", "cold_chain", "agritech", "retail", "ict"),
        "corridor_fit": "Fast €3,000-€5,000 matching capital per Farato/Brikama family enterprise",
    },
    {
        "code": "GIEPA_INCENTIVES",
        "name": "GIEPA Special Investment Certificate & Import Duty Waivers",
        "sponsor": "Gambia Investment & Export Promotion Agency (giepa.gm)",
        "typical_range_usd": "Duty/Tax Waiver + Land Facilitation",
        "requires_tin": True,
        "requires_academic_partner": False,
        "requires_eu_diaspora": False,
        "sectors": ("solar", "cold_chain", "ai_infrastructure", "export", "agritech"),
        "corridor_fit": "Zero customs duty on imported LiFePO4 batteries, solar inverters & edge servers",
    },
    {
        "code": "USADF_GRASSROOTS",
        "name": "U.S. African Development Foundation (USADF) — 100% African-Owned Co-op Grants",
        "sponsor": "USADF (U.S. Federal Independent Agency / Transatlantic Bridge)",
        "typical_range_usd": "50000-250000",
        "requires_tin": True,
        "requires_academic_partner": False,
        "requires_eu_diaspora": False,
        "sectors": ("agritech", "cold_chain", "solar", "youth_enterprise", "coop"),
        "corridor_fit": "Direct catalytic capital for 100% African-owned Farato-Brikama co-ops & women's kafos",
    },
    {
        "code": "BRIKAMA_YOUTH_FUNDS",
        "name": "Brikama North & South Youth Enterprise Seed Funds (BNYEF)",
        "sponsor": "Kombo / Brikama Community Youth Enterprise Initiatives",
        "typical_range_usd": "500-2500",
        "requires_tin": False,
        "requires_academic_partner": False,
        "requires_eu_diaspora": False,
        "sectors": ("youth_enterprise", "retail", "agritech", "ict", "solar"),
        "corridor_fit": "Rapid grassroots micro-seed for Brikama youth field technicians",
    },
)


def match_grants_for_enterprise(
    sector: str,
    has_gra_tin: bool,
    has_uset_academic_link: bool = False,
    has_eu_diaspora_sponsor: bool = False,
) -> List[Dict[str, Any]]:
    """Return ranked funding & duty-waiver programs matching a Farato/Brikama enterprise profile."""
    sector_norm = sector.strip().lower()
    matched = []
    for g in GAMBIA_CORRIDOR_GRANTS:
        if g["requires_tin"] and not has_gra_tin:
            continue
        if g["requires_academic_partner"] and not has_uset_academic_link:
            continue
        if g["requires_eu_diaspora"] and not has_eu_diaspora_sponsor:
            continue
        if sector_norm in g["sectors"] or sector_norm == "all":
            matched.append(dict(g))
    return matched


def _poisson_upper_tail_p(k: int, lam: float) -> float:
    """Exact P(X >= k) for X ~ Poisson(lam) using log-space terms to avoid overflow."""
    if k <= 0:
        return 1.0
    if lam <= 0.0:
        return 0.0
    cdf_below = 0.0
    log_lam = math.log(lam)
    for i in range(k):
        log_pmf = -lam + i * log_lam - math.lgamma(i + 1)
        cdf_below += math.exp(log_pmf)
    return max(0.0, min(1.0, 1.0 - cdf_below))


def score_intermediary_anomalies(
    broker_records: List[Dict[str, Any]],
    baseline_complaint_rate: float = 0.03,
    fdr_alpha: float = 0.05,
) -> List[Dict[str, Any]]:
    """
    Node 0 Broker/Preparer Integrity Shield (generalized from VisaFraudDetection):
    Evaluates visa, recruitment, or customs brokers on aggregate case counts (`total_cases`,
    `adverse_or_fraud_events`) using Poisson tail p-values + Benjamini-Hochberg FDR control.
    Stores ZERO individual youth or applicant PII.
    """
    enforce_zero_pii_floor(broker_records)
    if not broker_records:
        return []

    evaluated = []
    for row in broker_records:
        broker_id = str(row["broker_id"])
        n_cases = max(1, int(row["total_cases"]))
        k_bad = max(0, int(row["adverse_or_fraud_events"]))
        expected = max(0.05, n_cases * baseline_complaint_rate)
        p_val = _poisson_upper_tail_p(k_bad, expected)
        evaluated.append({
            "broker_id": broker_id,
            "total_cases": n_cases,
            "adverse_or_fraud_events": k_bad,
            "expected_events": round(expected, 3),
            "p_value": p_val,
        })

    # Benjamini-Hochberg step-up procedure
    evaluated.sort(key=lambda x: x["p_value"])
    m = len(evaluated)
    max_sig_rank = -1
    for idx, item in enumerate(evaluated):
        rank = idx + 1
        bh_thresh = (rank / m) * fdr_alpha
        item["bh_threshold"] = round(bh_thresh, 6)
        if item["p_value"] <= bh_thresh:
            max_sig_rank = idx

    for idx, item in enumerate(evaluated):
        item["flagged_fdr_controlled"] = idx <= max_sig_rank
        item["p_value"] = round(item["p_value"], 8)

    return evaluated
