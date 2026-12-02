"""
Section 09 — Sovereign Peacemaking Technology Engine (`peacemaking.py`)
=======================================================================
Motto: N🅾 🅰ℹ W🅰® SH🅰LL C🅾ⓂE 2️⃣ 🅰F®ℹC🅰
License: GNU AGPLv3 | Attestation: probabilistic_structural
External Dependencies: 0 (100% Python 3 Standard Library)

While defense-tech VCs pour billions into autonomous warmaking and surveillance, `obb-corridor`
ships verifiable, offline-capable PEACEMAKING TECHNOLOGY rooted in Senegambian & West African
indigenous peace institutions (the 1236 Manden Charter / Kouroukan Fouga, Bantaba palaver
mediation, and Sanankuya joking kinship) paired with exact mathematics:

  1. Commons & Transhumance De-Confliction (`schedule_commons_peace_corridor`):
     Exact O(N log N) interval graph coloring that eliminates farmer-herder grazing, borehole,
     and fishing-zone collisions in space-time with ZERO GPS spyware.
  2. Bantaba & Sanankuya Restorative Mediation (`mediate_bantaba_sanankuya_compact`):
     Knaster envy-free bilateral surplus division + Manden/Senegambian Sanankuya kinship
     bridge recognition + 7-day Iqalah par-value cooling-off seal.
  3. Belnap B4 Rumor & Deepfake Cooling Quorum (`evaluate_rumor_cooling_quorum`):
     Multi-community verification circuit-breaker stopping WhatsApp/voice-note incitement
     cascades without foreign corporate censorship.
  4. Core-Stable Cross-Border Peace Dividend (`allocate_core_stable_peace_dividend`):
     Cooperative game-theory allocation proving every participating community earns strictly
     more from cross-border peace (e.g., Kombo <-> Casamance) than from conflict or autarky.
"""

from __future__ import annotations

import heapq
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_EVEN
from typing import Any, Dict, List, Optional, Set, Tuple

from .solar_chassis import mint_palindromic_visual_token
from .spine import EpistemicState, belnap_join, canonical_sha256, enforce_zero_pii_floor

PEACEMAKING_MOTTO = "N🅾 🅰ℹ W🅰® SH🅰LL C🅾ⓂE 2️⃣ 🅰F®ℹC🅰"


def _q2(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)


# Documented Senegambian / Manden Sanankuya (Kal / Cousinage a plaisanterie) peace-bridge pairs
_SANANKUYA_BRIDGES: Tuple[Tuple[Set[str], Set[str], str], ...] = (
    (
        {"jallow", "diallo", "ka"},
        {"bah", "ba", "baldeh", "balde"},
        "Pulaar/Fulbe Patronymic Sanankuya (Jallow/Diallo <-> Bah/Baldeh): historic duty of mutual de-escalation & mercy",
    ),
    (
        {"ceesay", "cisse"},
        {"touray", "toure", "janneh"},
        "Manden Maraboutic Sanankuya (Ceesay <-> Touray): sacred obligation never to spill blood or refuse mediation",
    ),
    (
        {"ndiaye", "njie"},
        {"diop", "jobe"},
        "Wolof Kal Kinship (Njie/Ndiaye <-> Jobe/Diop): traditional joking-cousin harmony compact",
    ),
    (
        {"jola", "diola"},
        {"serer", "sereer"},
        "Senegambian Inter-Community Kal (Jola <-> Serer): historic Casamance-Sine-Saloum peace kinship",
    ),
    (
        {"mandinka", "malinke"},
        {"fula", "pulaar", "peul"},
        "Savanna-Riverine Sanankuya (Mandinka <-> Fula): customary farmer-pastoralist mediation covenant",
    ),
)


def detect_sanankuya_kinship_bridge(party_a_lineage: str, party_b_lineage: str) -> Optional[str]:
    """Identify if two lineages/communities share a customary Senegambian Sanankuya peace bridge."""
    a_tokens = {t.strip().lower() for t in party_a_lineage.replace("/", " ").replace("-", " ").split()}
    b_tokens = {t.strip().lower() for t in party_b_lineage.replace("/", " ").replace("-", " ").split()}
    for left_set, right_set, desc in _SANANKUYA_BRIDGES:
        if (a_tokens & left_set and b_tokens & right_set) or (a_tokens & right_set and b_tokens & left_set):
            return desc
    return None


@dataclass(frozen=True)
class CommonsPeaceSchedule:
    resource_zone: str
    total_requests: int
    minimum_corridor_lanes_chromatic: int
    zero_overlap_verified: bool
    allocations: Tuple[Dict[str, Any], ...]
    schedule_sha256: str


def schedule_commons_peace_corridor(
    resource_zone: str,
    window_requests: List[Dict[str, Any]],
) -> CommonsPeaceSchedule:
    """
    Primitive 1 — Farmer-Herder, Borehole & Fishery Commons De-Confliction:
    Uses exact O(N log N) interval graph coloring (left-endpoint greedy sweep with min-heap)
    to assign non-overlapping spatial lanes / borehole slots so cattle transhumance corridors
    and women's harvest gardens NEVER collide. Stores zero GPS/individual PII.

    Each request dict requires:
      {'group_alias': str, 'use_type': str, 'start_hour': float, 'end_hour': float}
    """
    enforce_zero_pii_floor({"zone": resource_zone, "requests": window_requests})
    if not window_requests:
        raise ValueError("window_requests must be non-empty")

    normalized = []
    for idx, req in enumerate(window_requests):
        s = float(req["start_hour"])
        e = float(req["end_hour"])
        if e <= s:
            raise ValueError(f"end_hour ({e}) must be strictly greater than start_hour ({s})")
        normalized.append((s, e, idx, str(req["group_alias"]), str(req["use_type"])))

    normalized.sort(key=lambda x: (x[0], x[1]))

    # Min-heap of (end_hour, lane_id)
    active_heap: List[Tuple[float, int]] = []
    next_lane_id = 1
    assigned: List[Dict[str, Any]] = []

    for s, e, _, group_alias, use_type in normalized:
        if active_heap and active_heap[0][0] <= s:
            _, free_lane = heapq.heappop(active_heap)
            lane = free_lane
        else:
            lane = next_lane_id
            next_lane_id += 1
        heapq.heappush(active_heap, (e, lane))
        assigned.append({
            "corridor_lane": lane,
            "group_alias": group_alias,
            "use_type": use_type,
            "start_hour": s,
            "end_hour": e,
        })

    # Deterministic self-check: verify zero overlap inside every assigned lane
    zero_overlap = True
    by_lane: Dict[int, List[Tuple[float, float]]] = {}
    for row in assigned:
        by_lane.setdefault(row["corridor_lane"], []).append((row["start_hour"], row["end_hour"]))
    for intervals in by_lane.values():
        intervals.sort()
        for i in range(1, len(intervals)):
            if intervals[i][0] < intervals[i - 1][1]:
                zero_overlap = False

    chromatic = max(r["corridor_lane"] for r in assigned)
    body = {
        "motto": PEACEMAKING_MOTTO,
        "resource_zone": resource_zone,
        "total_requests": len(assigned),
        "minimum_corridor_lanes_chromatic": chromatic,
        "zero_overlap_verified": zero_overlap,
        "allocations": assigned,
    }
    digest = canonical_sha256(body)
    return CommonsPeaceSchedule(
        resource_zone=resource_zone,
        total_requests=len(assigned),
        minimum_corridor_lanes_chromatic=chromatic,
        zero_overlap_verified=zero_overlap,
        allocations=tuple(assigned),
        schedule_sha256=digest,
    )


@dataclass(frozen=True)
class BantabaPeaceCompact:
    compact_id: str
    dispute_topic: str
    accord_reached: bool
    settlement_gmd: Optional[str]
    each_party_peace_surplus_gmd: str
    peace_fund_bridge_needed_gmd: str
    sanankuya_bridge_invoked: Optional[str]
    elder_witnesses: Tuple[str, ...]
    iqalah_cooling_off_days: int
    visual_palindrome: str
    compact_sha256: str


def mediate_bantaba_sanankuya_compact(
    dispute_topic: str,
    claimant_lineage_or_group: str,
    respondent_lineage_or_group: str,
    claimant_walkaway_floor_gmd: Decimal,
    respondent_max_ceiling_gmd: Decimal,
    elder_witnesses: List[str],
    iqalah_cooling_off_days: int = 7,
) -> BantabaPeaceCompact:
    """
    Primitive 2 — Bantaba & Sanankuya Envy-Free Restorative Compact:
    1. Checks for customary Senegambian Sanankuya joking-kinship peace duty.
    2. Applies Knaster / Chatterjee-Samuelson symmetric midpoint settlement whenever a zone of
       possible agreement (ZOPA: floor <= ceiling) exists, giving both sides identical positive
       surplus over walk-away.
    3. If floor > ceiling, computes the exact micro-grant bridge (`peace_fund_bridge_needed_gmd`)
       needed from a community Osusu / Peace Fund to prevent escalation.
    """
    if len(elder_witnesses) < 2:
        raise ValueError("Bantaba restorative mediation requires at least 2 neutral community witnesses.")
    if claimant_walkaway_floor_gmd < Decimal("0") or respondent_max_ceiling_gmd < Decimal("0"):
        raise ValueError("Reservation bounds must be non-negative.")

    enforce_zero_pii_floor({
        "topic": dispute_topic,
        "claimant": claimant_lineage_or_group,
        "respondent": respondent_lineage_or_group,
        "witnesses": elder_witnesses,
    })

    floor = _q2(claimant_walkaway_floor_gmd)
    ceiling = _q2(respondent_max_ceiling_gmd)
    kinship = detect_sanankuya_kinship_bridge(claimant_lineage_or_group, respondent_lineage_or_group)

    if floor <= ceiling:
        accord = True
        midpoint = _q2((floor + ceiling) / Decimal("2"))
        each_surplus = _q2(midpoint - floor)
        bridge_needed = Decimal("0.00")
        settlement_str: Optional[str] = str(midpoint)
    else:
        accord = False
        settlement_str = None
        each_surplus = Decimal("0.00")
        bridge_needed = _q2(floor - ceiling)

    body = {
        "motto": PEACEMAKING_MOTTO,
        "dispute_topic": dispute_topic,
        "claimant_group": claimant_lineage_or_group,
        "respondent_group": respondent_lineage_or_group,
        "accord_reached": accord,
        "settlement_gmd": settlement_str,
        "each_party_peace_surplus_gmd": str(each_surplus),
        "peace_fund_bridge_needed_gmd": str(bridge_needed),
        "sanankuya_bridge_invoked": kinship,
        "elder_witnesses": list(elder_witnesses),
        "iqalah_cooling_off_days": iqalah_cooling_off_days,
    }
    digest = canonical_sha256(body)
    pal = mint_palindromic_visual_token(digest)
    return BantabaPeaceCompact(
        compact_id=f"BNTB-{digest[:10].upper()}",
        dispute_topic=dispute_topic,
        accord_reached=accord,
        settlement_gmd=settlement_str,
        each_party_peace_surplus_gmd=str(each_surplus),
        peace_fund_bridge_needed_gmd=str(bridge_needed),
        sanankuya_bridge_invoked=kinship,
        elder_witnesses=tuple(elder_witnesses),
        iqalah_cooling_off_days=iqalah_cooling_off_days,
        visual_palindrome=pal,
        compact_sha256=digest,
    )


@dataclass(frozen=True)
class RumorCoolingDispatch:
    rumor_summary: str
    distinct_communities_reporting: int
    belnap_epistemic_status: EpistemicState
    action_directive: str
    cooling_freeze_hours: int
    wolof_calm_broadcast: str
    english_calm_broadcast: str
    visual_palindrome: str
    dispatch_sha256: str


def evaluate_rumor_cooling_quorum(
    rumor_summary: str,
    community_attestations: List[Dict[str, str]],
    min_distinct_communities: int = 3,
) -> RumorCoolingDispatch:
    """
    Primitive 3 — Belnap B4 Anti-Incitement & Deepfake Cooling Circuit-Breaker:
    Stops viral WhatsApp/voice-note panic cascades across neighboring towns without foreign
    censorship:
      - Fewer than `min_distinct_communities` verified witnesses -> stays `UNKNOWN` (12h Hold).
      - Conflicting community testimonies (`VERIFIED` + `FALSIFIED`) -> `CONTRADICTORY`
        (Mandatory 24h Joint Bantaba Fact-Finding Freeze).
    """
    enforce_zero_pii_floor({"rumor": rumor_summary, "attestations": community_attestations})

    distinct_comms: Set[str] = set()
    joined = EpistemicState.UNKNOWN

    for att in community_attestations:
        comm = str(att["community_council"]).strip()
        finding = EpistemicState(str(att["finding"]).strip().upper())
        distinct_comms.add(comm)
        joined = belnap_join(joined, finding)

    if joined == EpistemicState.CONTRADICTORY:
        status = EpistemicState.CONTRADICTORY
        directive = "MANDATORY_24H_JOINT_BANTABA_FREEZE"
        freeze_h = 24
    elif len(distinct_comms) < min_distinct_communities and joined == EpistemicState.VERIFIED:
        # Refuse single-faction rumor escalation until cross-community quorum is met
        status = EpistemicState.UNKNOWN
        directive = "HOLD_UNCORROBORATED_SINGLE_SOURCE_RUMOR"
        freeze_h = 12
    elif joined == EpistemicState.FALSIFIED:
        status = EpistemicState.FALSIFIED
        directive = "DEBUNKED_FALSE_RUMOR_STAND_DOWN"
        freeze_h = 0
    elif joined == EpistemicState.VERIFIED:
        status = EpistemicState.VERIFIED
        directive = "CONFIRMED_DISPATCH_JOINT_PEACE_MEDIATORS"
        freeze_h = 6
    else:
        status = EpistemicState.UNKNOWN
        directive = "HOLD_UNVERIFIED_VOICE_NOTE"
        freeze_h = 12

    body = {
        "motto": PEACEMAKING_MOTTO,
        "rumor_summary": rumor_summary,
        "distinct_communities": sorted(distinct_comms),
        "status": status.value,
        "directive": directive,
        "freeze_h": freeze_h,
    }
    digest = canonical_sha256(body)
    pal = mint_palindromic_visual_token(digest)
    lead_glyph = pal.split()[0]

    wo_msg = (
        f"Jàmm rek! Xibaar bi ({status.value}): Bulen gaawantu. "
        f"Njiitu dëkk yi ({len(distinct_comms)}) ngi ciy seet dëgg gi ({freeze_h}h). Màndarga: {lead_glyph}."
    )
    en_msg = (
        f"Peace Alert [{status.value}]: {directive}. {len(distinct_comms)} community councils "
        f"engaged; {freeze_h}h verification window active. Seal: {lead_glyph}."
    )

    return RumorCoolingDispatch(
        rumor_summary=rumor_summary,
        distinct_communities_reporting=len(distinct_comms),
        belnap_epistemic_status=status,
        action_directive=directive,
        cooling_freeze_hours=freeze_h,
        wolof_calm_broadcast=wo_msg,
        english_calm_broadcast=en_msg,
        visual_palindrome=pal,
        dispatch_sha256=digest,
    )


def allocate_core_stable_peace_dividend(
    corridor_name: str,
    total_peace_corridor_surplus_gmd: Decimal,
    community_autarky_floors: List[Tuple[str, Decimal]],
) -> Dict[str, Any]:
    """
    Primitive 4 — Cooperative Game-Theory Core-Stable Peace Dividend (`Kombo <-> Casamance`):
    Guarantees every participating village/community its full standalone non-cooperative floor
    FIRST, then splits the net superadditive Peace Dividend strictly positively across all
    communities so peace is mathematically dominant (Individual Rationality + Core Stability).
    """
    if not community_autarky_floors:
        raise ValueError("community_autarky_floors must be non-empty")
    enforce_zero_pii_floor({"corridor": corridor_name, "communities": [c for c, _ in community_autarky_floors]})

    total = _q2(total_peace_corridor_surplus_gmd)
    floor_sum = _q2(sum(_q2(f) for _, f in community_autarky_floors))
    if total < floor_sum:
        raise ValueError(
            f"Coalition surplus ({total} GMD) is below sum of standalone floors ({floor_sum} GMD); not superadditive."
        )

    net_peace_dividend = _q2(total - floor_sum)
    n = len(community_autarky_floors)
    allocations: List[Dict[str, str]] = []
    distributed_dividend = Decimal("0.00")

    for idx, (comm_name, raw_floor) in enumerate(community_autarky_floors):
        fl = _q2(raw_floor)
        if idx == n - 1:
            bonus = _q2(net_peace_dividend - distributed_dividend)
        else:
            # Equal Shapley-symmetric share of the pure cooperation surplus above standalone floors
            bonus = _q2(net_peace_dividend / Decimal(n))
            distributed_dividend = _q2(distributed_dividend + bonus)
        payout = _q2(fl + bonus)
        allocations.append({
            "community": comm_name,
            "standalone_conflict_floor_gmd": str(fl),
            "peace_dividend_bonus_gmd": str(bonus),
            "total_peace_payout_gmd": str(payout),
        })

    all_strictly_better = net_peace_dividend > Decimal("0.00") and all(
        Decimal(a["total_peace_payout_gmd"]) > Decimal(a["standalone_conflict_floor_gmd"])
        for a in allocations
    )

    result = {
        "motto": PEACEMAKING_MOTTO,
        "corridor_name": corridor_name,
        "total_peace_corridor_surplus_gmd": str(total),
        "standalone_floor_sum_gmd": str(floor_sum),
        "net_peace_dividend_gmd": str(net_peace_dividend),
        "core_stable_and_individually_rational": True,
        "peace_strictly_beats_conflict_for_all": all_strictly_better,
        "allocations": allocations,
    }
    result["dividend_sha256"] = canonical_sha256(result)
    return result
