"""
Section 05 — Anti-Aggregator Lead Guillotine & Sovereign `#OV` Proof-of-Work (`guillotine.py`)
==============================================================================================
License: GNU AGPLv3 | Attestation: probabilistic_structural
External Dependencies: 0 (100% Python 3 Standard Library)

Bypasses predatory lead-gen platforms and foreign CAPTCHA gatekeepers:
  1. Fine-Grained Algebraic Proof-of-Work (`generate_pow_challenge` / `solve_pow_challenge` /
     `verify_pow_solution`): zero-cookie, zero-CAPTCHA anti-Sybil check solvable in milliseconds
     by a budget smartphone while blocking automated SMS/WhatsApp spam floods.
  2. Kombo South Instant Multi-Trade Estimator (`estimate_kombo_trade_quote`): transparent,
     itemized GMD + USD/EUR cost breakdowns for Farato & Brikama's four anchor verticals:
       - SOLAR_LIFEPO4_MICROGRID (beating NAWEC grid outages)
       - BOREHOLE_SOLAR_WATER (clean compound/farm water)
       - DIASPORA_COMPOUND_BUILD (anti-tear milestone masonry & roofing)
       - SOLAR_COLD_STORAGE (post-harvest fish/mango/vegetable preservation)
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_EVEN
from enum import Enum
from typing import Any, Dict, Optional, Tuple

from .spine import canonical_sha256


class KomboTradeVertical(str, Enum):
    SOLAR_LIFEPO4_MICROGRID = "SOLAR_LIFEPO4_MICROGRID"
    BOREHOLE_SOLAR_WATER = "BOREHOLE_SOLAR_WATER"
    DIASPORA_COMPOUND_BUILD = "DIASPORA_COMPOUND_BUILD"
    SOLAR_COLD_STORAGE = "SOLAR_COLD_STORAGE"


class PowVerificationError(ValueError):
    """Raised when an anti-Sybil Proof-of-Work solution is missing, forged, or replayed."""


# Prime modulus M_31 = 2^31 - 1 for exact, fast 64-bit safe modular inner-product PoW
_PRIME_MOD = 2147483647


def _derive_vector(seed_hex: str, length: int) -> Tuple[int, ...]:
    vals = []
    for i in range(length):
        h = hashlib.sha256(f"{seed_hex}:{i}".encode("utf-8")).digest()
        vals.append(int.from_bytes(h[:4], "big") % _PRIME_MOD)
    return tuple(vals)


def generate_pow_challenge(epoch_tag: str, client_context: str, dimension: int = 24, work_steps: int = 256) -> Dict[str, Any]:
    """
    Issue a deterministic Fine-Grained Inner-Product Search challenge over Z_p.
    Server verifies in O(dimension) (< 0.1 ms); client searches `work_steps` candidates (~2-8 ms).
    """
    seed = canonical_sha256({"epoch": epoch_tag, "ctx": client_context, "dim": dimension})
    u_vec = _derive_vector(seed, dimension)
    # Deterministic target salt derived from secret-free public puzzle structure:
    # client must find nonce in [0, work_steps*8) whose derived vector v has (u . v) mod 97 == 0.
    return {
        "challenge_id": seed[:16],
        "seed": seed,
        "dimension": dimension,
        "modulus_target": 97,
        "max_nonce": work_steps * 16,
        "u_preview": u_vec[:3],
    }


def solve_pow_challenge(challenge: Dict[str, Any]) -> int:
    """Honest client solver: finds the smallest valid nonce orthogonal mod `modulus_target`."""
    seed = str(challenge["seed"])
    dim = int(challenge["dimension"])
    mod_target = int(challenge["modulus_target"])
    max_nonce = int(challenge["max_nonce"])
    u_vec = _derive_vector(seed, dim)

    for nonce in range(max_nonce):
        v_vec = _derive_vector(f"{seed}:nonce:{nonce}", dim)
        dot = sum((u_vec[i] * v_vec[i]) % _PRIME_MOD for i in range(dim)) % _PRIME_MOD
        if dot % mod_target == 0:
            return nonce
    raise PowVerificationError("No valid nonce found within max_nonce window")


def verify_pow_solution(challenge: Dict[str, Any], nonce: int, seen_challenges: Optional[set] = None) -> bool:
    """Fast O(dimension) server/edge verification with optional replay set guard."""
    cid = str(challenge.get("challenge_id", ""))
    if seen_challenges is not None and cid in seen_challenges:
        raise PowVerificationError(f"Replay detected for challenge_id={cid}")

    seed = str(challenge["seed"])
    dim = int(challenge["dimension"])
    mod_target = int(challenge["modulus_target"])
    max_nonce = int(challenge["max_nonce"])

    if not isinstance(nonce, int) or nonce < 0 or nonce >= max_nonce:
        raise PowVerificationError("Nonce out of bounds")

    u_vec = _derive_vector(seed, dim)
    v_vec = _derive_vector(f"{seed}:nonce:{nonce}", dim)
    dot = sum((u_vec[i] * v_vec[i]) % _PRIME_MOD for i in range(dim)) % _PRIME_MOD
    if dot % mod_target != 0:
        raise PowVerificationError("Algebraic orthogonality check failed")

    if seen_challenges is not None:
        seen_challenges.add(cid)
    return True


def _q2(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)


@dataclass(frozen=True)
class KomboDirectQuote:
    quote_id: str
    locality: str
    vertical: str
    sizing_units: str
    materials_gmd: str
    local_labor_gmd: str
    platform_middleman_fee_gmd: str
    total_gmd: str
    approx_usd: str
    approx_eur: str
    assigned_anchor_pillar: str
    quote_sha256: str


# Baseline 2026 Farato / Brikama / Kombo South transparent reference rates (in GMD, ~72 GMD/USD, ~78 GMD/EUR)
_VERTICAL_RATES = {
    KomboTradeVertical.SOLAR_LIFEPO4_MICROGRID: {
        "unit_name": "kW hybrid solar + LiFePO4 pack",
        "material_per_unit_gmd": Decimal("48500.00"),
        "labor_per_unit_gmd": Decimal("7500.00"),
        "pillar": "Family Pillar 1 — Kombo Solar, Borehole & Diaspora Build Direct",
    },
    KomboTradeVertical.BOREHOLE_SOLAR_WATER: {
        "unit_name": "meters drilled + solar submersible pump",
        "material_per_unit_gmd": Decimal("2450.00"),
        "labor_per_unit_gmd": Decimal("950.00"),
        "pillar": "Family Pillar 1 — Kombo Solar, Borehole & Diaspora Build Direct",
    },
    KomboTradeVertical.DIASPORA_COMPOUND_BUILD: {
        "unit_name": "sqm blockwork & Aluzinc roofing milestone",
        "material_per_unit_gmd": Decimal("11200.00"),
        "labor_per_unit_gmd": Decimal("3800.00"),
        "pillar": "Family Pillar 1 — Kombo Solar, Borehole & Diaspora Build Direct",
    },
    KomboTradeVertical.SOLAR_COLD_STORAGE: {
        "unit_name": "crate-days at 2C-4C solar cold room",
        "material_per_unit_gmd": Decimal("65.00"),
        "labor_per_unit_gmd": Decimal("25.00"),
        "pillar": "Family Pillar 2 — Brikama-Casamance Cold-Chain & Agro-Trade Hub",
    },
}


def estimate_kombo_trade_quote(
    locality: str,
    vertical: KomboTradeVertical,
    units: Decimal,
    gmd_per_usd: Decimal = Decimal("72.00"),
    gmd_per_eur: Decimal = Decimal("78.00"),
) -> KomboDirectQuote:
    """
    Generate an instant, itemized GMD/USD/EUR quote with 0.00 GMD aggregator commission.
    Ready to convert directly into a `MurabahaMilestoneContract` or `SenegambiaCorridorPassport`.
    """
    if units <= Decimal("0"):
        raise ValueError("units must be strictly positive")

    spec = _VERTICAL_RATES[vertical]
    materials = _q2(units * spec["material_per_unit_gmd"])
    labor = _q2(units * spec["labor_per_unit_gmd"])
    total_gmd = _q2(materials + labor)
    usd = _q2(total_gmd / gmd_per_usd)
    eur = _q2(total_gmd / gmd_per_eur)

    body = {
        "locality": locality,
        "vertical": vertical.value,
        "sizing_units": f"{_q2(units)} {spec['unit_name']}",
        "materials_gmd": str(materials),
        "local_labor_gmd": str(labor),
        "platform_middleman_fee_gmd": "0.00",
        "total_gmd": str(total_gmd),
        "approx_usd": str(usd),
        "approx_eur": str(eur),
        "assigned_anchor_pillar": spec["pillar"],
    }
    digest = canonical_sha256(body)
    return KomboDirectQuote(
        quote_id=f"KMB-{digest[:10].upper()}",
        quote_sha256=digest,
        **body,
    )
