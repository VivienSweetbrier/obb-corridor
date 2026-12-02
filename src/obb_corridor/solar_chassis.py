"""
Section 08 — Solar Voice Chassis (`Oracle_Pi`), Visual Receipts (`UVE`) & `X-Road` (`solar_chassis.py`)
=======================================================================================================
License: GNU AGPLv3 | Attestation: probabilistic_structural
External Dependencies: 0 (100% Python 3 Standard Library)

Bridges digital cryptographic proofs to physical village/market hardware and low-literacy UX:
  1. Palindromic Visual Receipt Token (`mint_palindromic_visual_token` / `verify_palindromic_token`):
     Deterministic 7-symbol symmetric palindrome derived from a SHA-256 receipt so traders can
     verify receipt authenticity visually in 0.5 seconds without reading hexadecimal strings.
  2. Multilingual Voice Receipt Renderer (`render_spoken_receipt`):
     Produces offline TTS scripts (`piper` / `espeak-ng` ready) in Wolof, Mandinka, Pulaar,
     French, and English for `Oracle_Pi` market/cold-room speakers.
  3. PAYGO Hardware Relay Gate (`authorize_hardware_relay`):
     Requires `EpistemicState.VERIFIED` + valid 64-hex SHA-256 receipt before unlatching solar
     cold lockers, borehole valves, or battery swap bays.
  4. NIIS X-Road Federated Envelope (`build_xroad_federated_headers`):
     Authentic federated municipal headers (`GM/COM/TIN/SUBSYSTEM`) with zero central data honeypot.
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import Dict, Tuple

from .spine import EpistemicState, canonical_sha256, enforce_zero_pii_floor

_OUTER_GLYPHS = ("🌞", "🌾", "🐟", "🌴", "🏺", "⚡", "💧", "🛡️")
_INNER_GLYPHS = ("⚙️", "🔗", "📦", "🔑", "🧭", "🪴", "🧱", "🔋")
_PIVOT_GLYPHS = ("⚖️", "🌟", "✅", "🏛️")


def mint_palindromic_visual_token(receipt_sha256: str) -> str:
    """
    Mint an odd-length 7-glyph symmetric palindrome (`A B C P C B A`) bound to `receipt_sha256`.
    Inspired by UVE (`asemic_lisp.js`) structural symmetry verification.
    """
    if len(receipt_sha256) != 64:
        raise ValueError("receipt_sha256 must be a 64-character hex digest")
    b = bytes.fromhex(receipt_sha256)
    g1 = _OUTER_GLYPHS[b[0] % len(_OUTER_GLYPHS)]
    g2 = _INNER_GLYPHS[b[1] % len(_INNER_GLYPHS)]
    g3 = _OUTER_GLYPHS[b[2] % len(_OUTER_GLYPHS)]
    pivot = _PIVOT_GLYPHS[b[3] % len(_PIVOT_GLYPHS)]
    return f"{g1} {g2} {g3} {pivot} {g3} {g2} {g1}"


def verify_palindromic_visual_token(token: str, receipt_sha256: str) -> bool:
    """Verify both structural odd-length palindromic symmetry and exact cryptographic binding."""
    parts = token.strip().split()
    if len(parts) != 7 or parts != parts[::-1]:
        return False
    return token.strip() == mint_palindromic_visual_token(receipt_sha256)


def render_spoken_receipt(
    language: str,
    amount_gmd: str,
    item_summary: str,
    visual_palindrome: str,
) -> str:
    """
    Render local-language spoken confirmation text for offline Raspberry Pi (`Oracle_Pi`) audio.
    Supports Wolof, Mandinka, Pulaar, French, and English.
    """
    lang = language.strip().lower()
    short_code = visual_palindrome.split()[0]
    if lang == "wolof":
        return (
            f"Jërëjëf. Fay gi dëggëntaan na: {amount_gmd} Dalasi ngir {item_summary}. "
            f"Màndarga dëgg: {short_code}."
        )
    if lang == "mandinka":
        return (
            f"Abaraka. Joo koo laa-tii-yaata: Dalasi {amount_gmd}, {item_summary} kama. "
            f"Taamansayoo: {short_code}."
        )
    if lang in ("pulaar", "fula"):
        return (
            f"Jaraama. Yoɓugol ngol tabitii: Dalasi {amount_gmd} ngam {item_summary}. "
            f"Maande: {short_code}."
        )
    if lang == "french":
        return (
            f"Paiement vérifié : {amount_gmd} Dalasis pour {item_summary}. "
            f"Symbole de contrôle : {short_code}."
        )
    return (
        f"Receipt verified: {amount_gmd} Dalasi for {item_summary}. "
        f"Visual seal starts with {short_code}."
    )


@dataclass(frozen=True)
class HardwareActuationCommand:
    command_id: str
    node_id: str
    gpio_relay_channel: int
    unlock_seconds: int
    spoken_audio_text: str
    visual_palindrome: str
    receipt_sha256: str
    authorized: bool


def authorize_hardware_relay(
    node_id: str,
    epistemic_state: EpistemicState,
    receipt_sha256: str,
    gpio_relay_channel: int,
    unlock_seconds: int,
    amount_gmd: str,
    item_summary: str,
    language: str = "Wolof",
) -> HardwareActuationCommand:
    """
    Gate physical PAYGO actuation (`Oracle_Pi` cold-room locker / solar bay / borehole valve)
    strictly behind Sweetbrier Node 1 (`EpistemicState.VERIFIED`).
    """
    if epistemic_state != EpistemicState.VERIFIED:
        raise PermissionError(
            f"Hardware actuation denied: epistemic_state={epistemic_state.value} (must be VERIFIED)."
        )
    if len(receipt_sha256) != 64:
        raise ValueError("Valid 64-hex receipt_sha256 required for hardware actuation.")
    if not (1 <= unlock_seconds <= 3600):
        raise ValueError("unlock_seconds must be bounded in [1, 3600].")

    pal = mint_palindromic_visual_token(receipt_sha256)
    spoken = render_spoken_receipt(language, amount_gmd, item_summary, pal)
    cmd_hash = canonical_sha256({
        "node_id": node_id,
        "gpio": gpio_relay_channel,
        "receipt": receipt_sha256,
        "seconds": unlock_seconds,
    })
    return HardwareActuationCommand(
        command_id=f"ACT-{cmd_hash[:10].upper()}",
        node_id=node_id,
        gpio_relay_channel=gpio_relay_channel,
        unlock_seconds=unlock_seconds,
        spoken_audio_text=spoken,
        visual_palindrome=pal,
        receipt_sha256=receipt_sha256,
        authorized=True,
    )


def build_xroad_federated_headers(
    client_subsystem: str,
    service_subsystem: str,
    payload: Dict[str, object],
    epistemic_state: EpistemicState = EpistemicState.VERIFIED,
) -> Tuple[Dict[str, str], str]:
    """
    Build NIIS X-Road REST Federated Security Server headers for Gambia/Senegambia nodes
    (e.g., `GM/COOP/FARATO-SOLAR-01/COLDCHAIN` -> `GM/GOV/USET-UNIPOD/AUDIT`).
    Enforces Zero-PII Floor before any inter-node wire exchange.
    """
    enforce_zero_pii_floor(payload)
    digest = canonical_sha256(payload)
    req_id = str(uuid.uuid5(uuid.NAMESPACE_OID, f"{client_subsystem}:{service_subsystem}:{digest}"))
    headers = {
        "X-Road-Client": client_subsystem,
        "X-Road-Service": service_subsystem,
        "X-Road-Id": req_id,
        "X-OBB-Epistemic-State": epistemic_state.value,
        "X-OBB-Payload-SHA256": digest,
        "X-OBB-Attestation": "probabilistic_structural",
    }
    return headers, digest
