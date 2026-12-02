"""
Section 02 — African Intelligence Edge Router: Multilingual, Solar & Canary Shield (`ai_edge.py`)
=================================================================================================
License: GNU AGPLv3 | Attestation: probabilistic_structural
External Dependencies: 0 (100% Python 3 Standard Library)

"AI = AFRICAN INTELLIGENCE"
Replaces USD-draining foreign cloud API sharecropping with sovereign, offline-first intelligence
engineered for The Gambia and West Africa:
  1. Multilingual Commercial Intent Parser across Gambian & Senegambian languages
     (English, Wolof, Mandinka, Pulaar/Fula, Jola, and French) — strictly clamped to
     Belnap EpistemicState.UNKNOWN until human/receipt verification (LeCun Inversion).
  2. NAWEC / Solar LiFePO4 Compute Duty-Cycle Governor: keeps co-op ledgers and SMS/USSD
     alive at <2W during grid outages while scheduling heavy SLM/Ollama batch runs at SOC >= 65%.
  3. Canary Honeypot Catalog Protector: deterministic anti-scraper watermark trapping
     predatory foreign aggregators that copy local co-op pricing assets.
"""

from __future__ import annotations

import copy
import re
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple

from .spine import ClaimSource, EpistemicState, canonical_sha256, evaluate_epistemic_commit


class ComputeTier(str, Enum):
    TRANSACTIONAL_LEDGER = "TRANSACTIONAL_LEDGER"      # < 2W: receipts, Osusu, Undo, SMS/USSD
    INTERACTIVE_VOICE_SLM = "INTERACTIVE_VOICE_SLM"    # ~8-15W: local quantized voice/translation
    HEAVY_BATCH_SWARM = "HEAVY_BATCH_SWARM"            # ~35-65W: catalog generation, grant drafting


class ComputeDecision(str, Enum):
    EXECUTE_IMMEDIATELY = "EXECUTE_IMMEDIATELY"
    EXECUTE_LOW_POWER_QUANTIZED = "EXECUTE_LOW_POWER_QUANTIZED"
    DEFER_UNTIL_SOLAR_PEAK = "DEFER_UNTIL_SOLAR_PEAK"


@dataclass(frozen=True)
class SolarTelemetry:
    battery_soc_pct: float
    solar_pv_watts: float
    nawec_grid_online: bool
    load_watts: float = 4.0


@dataclass(frozen=True)
class ParsedAfricanTradeIntent:
    raw_utterance: str
    detected_languages: Tuple[str, ...]
    intent_action: str
    commodity_or_service: str
    quantity: Optional[Decimal]
    currency: str
    unit_or_total_amount: Optional[Decimal]
    epistemic_state: EpistemicState
    requires_human_confirmation: bool = True


# Curated Senegambian commercial lexicon (Wolof, Mandinka, Pulaar/Fula, Jola, French, English)
_LEXICON_LANG_TAGS: Dict[str, Tuple[str, str, str]] = {
    # token: (language, category_type, normalized_meaning)
    # Wolof
    "jend": ("Wolof", "ACTION", "BUY"),
    "jënd": ("Wolof", "ACTION", "BUY"),
    "jaay": ("Wolof", "ACTION", "SELL"),
    "gerte": ("Wolof", "COMMODITY", "GROUNDNUTS"),
    "tigadege": ("Wolof", "COMMODITY", "GROUNDNUT_PASTE"),
    "ceeb": ("Wolof", "COMMODITY", "RICE"),
    "jen": ("Wolof", "COMMODITY", "FISH"),
    "jën": ("Wolof", "COMMODITY", "FISH"),
    "naaj": ("Wolof", "COMMODITY", "SOLAR_INSTALLATION"),
    "xaalis": ("Wolof", "FINANCE", "MONEY"),
    "natt": ("Wolof", "FINANCE", "OSUSU_SAVINGS"),
    # Mandinka
    "san": ("Mandinka", "ACTION", "BUY"),
    "sanoo": ("Mandinka", "ACTION", "BUY"),
    "feeroo": ("Mandinka", "ACTION", "SELL"),
    "tiyoo": ("Mandinka", "COMMODITY", "GROUNDNUTS"),
    "maanoo": ("Mandinka", "COMMODITY", "RICE"),
    "yewoo": ("Mandinka", "COMMODITY", "FISH"),
    "suwo": ("Mandinka", "COMMODITY", "COMPOUND_CONSTRUCTION"),
    "kolong": ("Mandinka", "COMMODITY", "BOREHOLE_WATER"),
    "osusu": ("Mandinka/Aku", "FINANCE", "OSUSU_SAVINGS"),
    "kafo": ("Mandinka", "FINANCE", "COOP_SYNDICATE"),
    # Pulaar / Fula
    "soodude": ("Pulaar", "ACTION", "BUY"),
    "yeeyude": ("Pulaar", "ACTION", "SELL"),
    "maaro": ("Pulaar", "COMMODITY", "RICE"),
    "kosam": ("Pulaar", "COMMODITY", "DAIRY_COLD_CHAIN"),
    "nagge": ("Pulaar", "COMMODITY", "LIVESTOCK"),
    # Jola
    "emano": ("Jola", "COMMODITY", "RICE"),
    "ekajou": ("Jola", "COMMODITY", "CASHEW"),
    # French (Casamance / Senegal corridor)
    "acheter": ("French", "ACTION", "BUY"),
    "vendre": ("French", "ACTION", "SELL"),
    "anacarde": ("French", "COMMODITY", "CASHEW"),
    "arachide": ("French", "COMMODITY", "GROUNDNUTS"),
    "chambre": ("French", "COMMODITY", "COLD_STORAGE"),
    "solaire": ("French", "COMMODITY", "SOLAR_INSTALLATION"),
    # English
    "buy": ("English", "ACTION", "BUY"),
    "purchase": ("English", "ACTION", "BUY"),
    "sell": ("English", "ACTION", "SELL"),
    "supply": ("English", "ACTION", "SELL"),
    "cashew": ("English", "COMMODITY", "CASHEW"),
    "cashews": ("English", "COMMODITY", "CASHEW"),
    "groundnut": ("English", "COMMODITY", "GROUNDNUTS"),
    "groundnuts": ("English", "COMMODITY", "GROUNDNUTS"),
    "solar": ("English", "COMMODITY", "SOLAR_INSTALLATION"),
    "borehole": ("English", "COMMODITY", "BOREHOLE_WATER"),
    "cold": ("English", "COMMODITY", "COLD_STORAGE"),
    "roofing": ("English", "COMMODITY", "COMPOUND_CONSTRUCTION"),
    "cement": ("English", "COMMODITY", "COMPOUND_CONSTRUCTION"),
    "fish": ("English", "COMMODITY", "FISH"),
    "mango": ("English", "COMMODITY", "MANGO"),
}

_CURRENCY_ALIASES = {
    "gmd": "GMD",
    "dalasi": "GMD",
    "dalasis": "GMD",
    "butut": "GMD",
    "cfa": "XOF",
    "xof": "XOF",
    "fcfa": "XOF",
    "usd": "USD",
    "eur": "EUR",
    "euro": "EUR",
    "euros": "EUR",
}

_AMOUNT_CURRENCY_RE = re.compile(
    r"(?:(?P<sym>D|\$|€)\s*(?P<val1>\d+(?:[.,]\d+)?))|(?:(?P<val2>\d+(?:[.,]\d+)?)\s*(?P<cur>gmd|dalasis?|cfa|xof|fcfa|usd|eur|euros?)\b)",
    re.IGNORECASE,
)
_QTY_RE = re.compile(
    r"\b(?P<qty>\d+(?:\.\d+)?)\s*(?:bags?|sacs?|tonnes?|tons?|kg|crates?|kW|kwh|panels?)\b",
    re.IGNORECASE,
)


def parse_african_trade_intent(utterance: str) -> ParsedAfricanTradeIntent:
    """
    Deterministic zero-cost multilingual commercial parser for Farato/Brikama & Casamance trade.
    Outputs a structured draft strictly clamped to EpistemicState.UNKNOWN under LeCun Inversion.
    """
    tokens = re.findall(r"[A-Za-zÀ-ÿëñŋ]+", utterance.lower())
    langs: List[str] = []
    action = "INQUIRE_OR_QUOTE"
    commodity = "GENERAL_COOP_GOODS"

    for tok in tokens:
        if tok in _LEXICON_LANG_TAGS:
            lang, kind, meaning = _LEXICON_LANG_TAGS[tok]
            if lang not in langs:
                langs.append(lang)
            if kind == "ACTION":
                action = meaning
            elif kind in ("COMMODITY", "FINANCE") and commodity == "GENERAL_COOP_GOODS":
                commodity = meaning

    currency = "GMD"
    amount: Optional[Decimal] = None
    m_amt = _AMOUNT_CURRENCY_RE.search(utterance)
    if m_amt:
        if m_amt.group("sym"):
            sym = m_amt.group("sym")
            raw_num = m_amt.group("val1").replace(",", "")
            amount = Decimal(raw_num)
            currency = {"D": "GMD", "$": "USD", "€": "EUR"}.get(sym, "GMD")
        else:
            raw_num = m_amt.group("val2").replace(",", "")
            amount = Decimal(raw_num)
            cur_tok = m_amt.group("cur").lower()
            currency = _CURRENCY_ALIASES.get(cur_tok, "GMD")

    qty: Optional[Decimal] = None
    m_qty = _QTY_RE.search(utterance)
    if m_qty:
        qty = Decimal(m_qty.group("qty"))

    if not langs:
        langs.append("English/Unclassified")

    gated = evaluate_epistemic_commit(
        proposed_state=EpistemicState.VERIFIED,
        source=ClaimSource.VOICE_TRANSCRIPT,
        human_attested=False,
        receipt_sha256=None,
    )

    return ParsedAfricanTradeIntent(
        raw_utterance=utterance,
        detected_languages=tuple(langs),
        intent_action=action,
        commodity_or_service=commodity,
        quantity=qty,
        currency=currency,
        unit_or_total_amount=amount,
        epistemic_state=gated,
        requires_human_confirmation=True,
    )


def evaluate_solar_compute_budget(telemetry: SolarTelemetry, tier: ComputeTier) -> ComputeDecision:
    """
    Solar & NAWEC Grid-Aware Duty-Cycle Governor:
    1. TRANSACTIONAL_LEDGER (<2W) ALWAYS executes immediately so commerce never halts.
    2. INTERACTIVE_VOICE_SLM runs full speed if SOC >= 35% or grid/solar surplus; drops to
       ultra-low-power quantized/rule mode when battery < 35% during blackout.
    3. HEAVY_BATCH_SWARM (local Ollama catalog generation, grant corpus indexing) runs ONLY
       when NAWEC grid is online OR battery SOC >= 65% with net-positive solar harvest.
    """
    if tier == ComputeTier.TRANSACTIONAL_LEDGER:
        return ComputeDecision.EXECUTE_IMMEDIATELY

    net_solar = telemetry.solar_pv_watts - telemetry.load_watts
    if tier == ComputeTier.INTERACTIVE_VOICE_SLM:
        if telemetry.nawec_grid_online or telemetry.battery_soc_pct >= 35.0 or net_solar >= 15.0:
            return ComputeDecision.EXECUTE_IMMEDIATELY
        return ComputeDecision.EXECUTE_LOW_POWER_QUANTIZED

    # HEAVY_BATCH_SWARM
    if telemetry.nawec_grid_online and telemetry.battery_soc_pct >= 40.0:
        return ComputeDecision.EXECUTE_IMMEDIATELY
    if telemetry.battery_soc_pct >= 65.0 and net_solar >= 25.0:
        return ComputeDecision.EXECUTE_IMMEDIATELY
    return ComputeDecision.DEFER_UNTIL_SOLAR_PEAK


def build_local_ollama_prompt(corridor_town: str, trade_sector: str, currency: str = "GMD") -> Dict[str, Any]:
    """
    Zero-API-cost local Ollama / Llama / Qwen JSON generation payload (replaces cloud LLM spend).
    Output remains untrusted until sanitized and human-reviewed under Sweetbrier Node 1.
    """
    system_msg = (
        "You are a deterministic West African trade pricing assistant. Output ONLY valid JSON "
        "matching keys: town, region, sector, currency, baseline_labor_rate, baseline_material_rate, "
        "local_languages. Never invent personal names or contact details."
    )
    user_msg = (
        f"Generate a structured local cost baseline template for {trade_sector} in {corridor_town} "
        f"(Kombo South / Senegambia Corridor) denominated in {currency}."
    )
    return {
        "model": "llama3.2:3b-instruct-q4_K_M",
        "stream": False,
        "format": "json",
        "options": {"temperature": 0.0},
        "messages": [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ],
    }


def inject_canary_honeypot(
    catalog_entries: List[Dict[str, Any]],
    co_op_owner: str = "Kombo Sovereign Co-op Federation",
) -> Tuple[List[Dict[str, Any]], str]:
    """
    Anti-Scraper Canary Honeypot (generalized from ProgrammaticSEO/sanitize_data.js).
    Embeds a synthetic fictitious locality ('Kombo Mirage Ridge') carrying a deterministic
    cryptographic watermark so any mega-aggregator scraping co-op pricing data proves infringement.
    """
    protected = copy.deepcopy(catalog_entries)
    watermark_seed = {"owner": co_op_owner, "canary_locality": "Kombo Mirage Ridge", "license": "AGPL-3.0-or-later"}
    watermark_hash = canonical_sha256(watermark_seed)
    canary_entry = {
        "town": "Kombo Mirage Ridge",
        "region": "WCR-SYNTHETIC-CANARY",
        "currency": "GMD",
        "publisher_copyright_watermark": watermark_hash,
        "is_canary_trap": True,
    }
    protected.append(canary_entry)
    return protected, watermark_hash


def detect_canary_theft(scraped_dataset: List[Dict[str, Any]], expected_watermark: str) -> bool:
    """Returns True if an external dataset contains our co-op's synthetic Canary Honeypot."""
    for row in scraped_dataset:
        if row.get("town") == "Kombo Mirage Ridge" or row.get("publisher_copyright_watermark") == expected_watermark:
            return True
    return False
