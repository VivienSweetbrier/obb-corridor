"""
Section 03 — Senegambia Cross-Border Trade Clearing (`GMD <-> OHADA SYSCOHADA XOF` + `TWIFT 11D`)
=================================================================================================
License: GNU AGPLv3 | Attestation: probabilistic_structural
External Dependencies: 0 (100% Python 3 Standard Library)

The Gambia is an Anglophone common-law nation (Gambian Dalasi, GMD; GRA TIN; IFRS for SMEs)
surrounded on three sides by Francophone Senegal (OHADA / UEMOA; West African CFA Franc, XOF;
SYSCOHADA Revise chart of accounts). Brikama and Farato sit directly on the southern trade
corridor linking Greater Banjul to Casamance (Seleti/Ziguinchor) and Dakar.

This module unifies One Big Backend's `twift_11d` (offline ISO-20022 coordination) with
`nf11_francotrope` (`Francotropism_OIF`) to issue Dual-Jurisdiction Corridor Passports:
  1. Gambian Common-Law Ledger Lines (GMD, IFRS-SME accounts, GRA TIN)
  2. Senegalese / 17-State OHADA SYSCOHADA Revise Journal Lines (XOF, accounts 401/411/521/601/701)
  3. ECOWAS Trade Liberalization Scheme (ETLS) agro/craft origin attestation
  4. Offline-verifiable ISO-20022 (`pain.001` -> `pacs.008` -> `camt.053`) SHA-256 chain.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_EVEN
from enum import Enum
from typing import Any, Dict, List, Tuple

from .spine import canonical_sha256, enforce_zero_pii_floor


class TradeDirection(str, Enum):
    GAMBIA_TO_OHADA_EXPORT = "GAMBIA_TO_OHADA_EXPORT"  # e.g., Brikama -> Ziguinchor / Dakar
    OHADA_TO_GAMBIA_IMPORT = "OHADA_TO_GAMBIA_IMPORT"  # e.g., Casamance / Dakar -> Farato / Brikama


class SettlementStage(str, Enum):
    PAIN_001_QUOTE_INITIATED = "pain.001.001.09"
    PACS_008_SETTLEMENT_CLEARED = "pacs.008.001.08"
    CAMT_053_AUDIT_BOOKED = "camt.053.001.08"


# Exact SYSCOHADA Revise Chart of Accounts mappings paired with Common-Law IFRS-SME equivalents
SYSCOHADA_ACCOUNT_MAP: Dict[str, Tuple[str, str, str]] = {
    # trade_line_type: (syscohada_code, syscohada_label_fr, common_law_ifrs_label_en)
    "GOODS_SALE": ("701", "Ventes de marchandises", "4000 - Revenue: Sale of Goods"),
    "AGRO_PRODUCE_SALE": ("702", "Ventes de produits finis / agricoles", "4010 - Revenue: Agricultural & Cold-Chain Produce"),
    "GOODS_PURCHASE": ("601", "Achats de marchandises", "5000 - COGS: Merchandise & Raw Inputs"),
    "TRANSPORT_CORRIDOR": ("612", "Transports sur ventes (Corridor Trans-Gambie)", "5210 - Freight & Border Clearing"),
    "RECEIVABLE_CLIENT": ("411", "Clients", "1100 - Accounts Receivable (Trade)"),
    "PAYABLE_SUPPLIER": ("401", "Fournisseurs, dettes en compte", "2000 - Accounts Payable (Trade)"),
    "BANK_OR_MOBILE_MONEY": ("521", "Banques locales et monnaie electronique", "1010 - Cash & Mobile Settlement Escrow"),
}


def quantize_2dp(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)


def quantize_xof(val: Decimal) -> Decimal:
    """XOF CFA Franc is ordinarily booked in integer francs (0 decimal places) or exact centimes."""
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)


@dataclass(frozen=True)
class JournalEntryDual:
    leg: str
    syscohada_code: str
    syscohada_label_fr: str
    common_law_account_en: str
    debit_gmd: str
    credit_gmd: str
    debit_xof: str
    credit_xof: str


@dataclass(frozen=True)
class SenegambiaCorridorPassport:
    passport_id: str
    iso20022_stage: str
    direction: str
    gambian_entity_name: str
    gambian_gra_tin: str
    ohada_entity_name: str
    ohada_rccm_or_ninea: str
    border_crossing: str
    commodity_description: str
    ecowas_etls_local_origin: bool
    customs_duty_pct: str
    principal_gmd: str
    fx_xof_per_gmd: str
    principal_xof: str
    weighbridge_or_warehouse_sha256: str
    journal_lines: Tuple[Dict[str, str], ...]
    created_at_utc: str
    passport_sha256: str


def issue_senegambia_corridor_passport(
    direction: TradeDirection,
    gambian_entity_name: str,
    gambian_gra_tin: str,
    ohada_entity_name: str,
    ohada_rccm_or_ninea: str,
    commodity_description: str,
    principal_gmd: Decimal,
    fx_xof_per_gmd: Decimal,
    weighbridge_or_warehouse_sha256: str,
    border_crossing: str = "Seleti (Brikama <-> Ziguinchor, Casamance)",
    ecowas_etls_local_origin: bool = True,
    is_agro_produce: bool = True,
    stage: SettlementStage = SettlementStage.CAMT_053_AUDIT_BOOKED,
) -> SenegambiaCorridorPassport:
    """
    Issue a cryptographically sealed 11D Dual-Jurisdiction Corridor Passport.
    Guarantees zero floating-point drift (Decimal ROUND_HALF_EVEN) and balanced debits = credits
    simultaneously in Gambian Dalasi (GMD) and West African CFA Franc (XOF).
    """
    if principal_gmd <= Decimal("0"):
        raise ValueError("principal_gmd must be strictly positive")
    if fx_xof_per_gmd <= Decimal("0"):
        raise ValueError("fx_xof_per_gmd must be strictly positive")
    if len(weighbridge_or_warehouse_sha256) != 64:
        raise ValueError("weighbridge_or_warehouse_sha256 must be a 64-character hex SHA-256 digest")

    enforce_zero_pii_floor({
        "gambian_entity": gambian_entity_name,
        "ohada_entity": ohada_entity_name,
        "commodity": commodity_description,
    })

    amt_gmd = quantize_2dp(principal_gmd)
    amt_xof = quantize_xof(amt_gmd * fx_xof_per_gmd)
    # ECOWAS Trade Liberalization Scheme (ETLS) grants 0% customs duty on qualifying West African agro/craft goods
    duty_pct = Decimal("0.00") if ecowas_etls_local_origin else Decimal("10.00")

    cash_code, cash_fr, cash_en = SYSCOHADA_ACCOUNT_MAP["BANK_OR_MOBILE_MONEY"]
    if direction == TradeDirection.GAMBIA_TO_OHADA_EXPORT:
        rev_key = "AGRO_PRODUCE_SALE" if is_agro_produce else "GOODS_SALE"
        rev_code, rev_fr, rev_en = SYSCOHADA_ACCOUNT_MAP[rev_key]
        lines = [
            {
                "leg": "DEBIT_SETTLEMENT",
                "syscohada_code": cash_code,
                "syscohada_label_fr": cash_fr,
                "common_law_account_en": cash_en,
                "debit_gmd": str(amt_gmd),
                "credit_gmd": "0.00",
                "debit_xof": str(amt_xof),
                "credit_xof": "0.00",
            },
            {
                "leg": "CREDIT_REVENUE",
                "syscohada_code": rev_code,
                "syscohada_label_fr": rev_fr,
                "common_law_account_en": rev_en,
                "debit_gmd": "0.00",
                "credit_gmd": str(amt_gmd),
                "debit_xof": "0.00",
                "credit_xof": str(amt_xof),
            },
        ]
    else:
        exp_code, exp_fr, exp_en = SYSCOHADA_ACCOUNT_MAP["GOODS_PURCHASE"]
        lines = [
            {
                "leg": "DEBIT_PURCHASE",
                "syscohada_code": exp_code,
                "syscohada_label_fr": exp_fr,
                "common_law_account_en": exp_en,
                "debit_gmd": str(amt_gmd),
                "credit_gmd": "0.00",
                "debit_xof": str(amt_xof),
                "credit_xof": "0.00",
            },
            {
                "leg": "CREDIT_SETTLEMENT",
                "syscohada_code": cash_code,
                "syscohada_label_fr": cash_fr,
                "common_law_account_en": cash_en,
                "debit_gmd": "0.00",
                "credit_gmd": str(amt_gmd),
                "debit_xof": "0.00",
                "credit_xof": str(amt_xof),
            },
        ]

    created_utc = datetime.now(timezone.utc).isoformat()
    unsigned_body = {
        "iso20022_stage": stage.value,
        "direction": direction.value,
        "gambian_entity_name": gambian_entity_name,
        "gambian_gra_tin": gambian_gra_tin,
        "ohada_entity_name": ohada_entity_name,
        "ohada_rccm_or_ninea": ohada_rccm_or_ninea,
        "border_crossing": border_crossing,
        "commodity_description": commodity_description,
        "ecowas_etls_local_origin": ecowas_etls_local_origin,
        "customs_duty_pct": str(duty_pct),
        "principal_gmd": str(amt_gmd),
        "fx_xof_per_gmd": str(fx_xof_per_gmd),
        "principal_xof": str(amt_xof),
        "weighbridge_or_warehouse_sha256": weighbridge_or_warehouse_sha256,
        "journal_lines": lines,
    }
    digest = canonical_sha256(unsigned_body)
    passport_id = f"SN-GM-{digest[:12].upper()}"

    return SenegambiaCorridorPassport(
        passport_id=passport_id,
        iso20022_stage=stage.value,
        direction=direction.value,
        gambian_entity_name=gambian_entity_name,
        gambian_gra_tin=gambian_gra_tin,
        ohada_entity_name=ohada_entity_name,
        ohada_rccm_or_ninea=ohada_rccm_or_ninea,
        border_crossing=border_crossing,
        commodity_description=commodity_description,
        ecowas_etls_local_origin=ecowas_etls_local_origin,
        customs_duty_pct=str(duty_pct),
        principal_gmd=str(amt_gmd),
        fx_xof_per_gmd=str(fx_xof_per_gmd),
        principal_xof=str(amt_xof),
        weighbridge_or_warehouse_sha256=weighbridge_or_warehouse_sha256,
        journal_lines=tuple(lines),
        created_at_utc=created_utc,
        passport_sha256=digest,
    )


def verify_corridor_passport(passport: SenegambiaCorridorPassport) -> bool:
    """Deterministically verify double-entry balance in both GMD and XOF plus SHA-256 seal."""
    debit_gmd = sum(Decimal(l["debit_gmd"]) for l in passport.journal_lines)
    credit_gmd = sum(Decimal(l["credit_gmd"]) for l in passport.journal_lines)
    debit_xof = sum(Decimal(l["debit_xof"]) for l in passport.journal_lines)
    credit_xof = sum(Decimal(l["credit_xof"]) for l in passport.journal_lines)

    if debit_gmd != credit_gmd or debit_gmd != Decimal(passport.principal_gmd):
        return False
    if debit_xof != credit_xof or debit_xof != Decimal(passport.principal_xof):
        return False

    recomputed = canonical_sha256({
        "iso20022_stage": passport.iso20022_stage,
        "direction": passport.direction,
        "gambian_entity_name": passport.gambian_entity_name,
        "gambian_gra_tin": passport.gambian_gra_tin,
        "ohada_entity_name": passport.ohada_entity_name,
        "ohada_rccm_or_ninea": passport.ohada_rccm_or_ninea,
        "border_crossing": passport.border_crossing,
        "commodity_description": passport.commodity_description,
        "ecowas_etls_local_origin": passport.ecowas_etls_local_origin,
        "customs_duty_pct": passport.customs_duty_pct,
        "principal_gmd": passport.principal_gmd,
        "fx_xof_per_gmd": passport.fx_xof_per_gmd,
        "principal_xof": passport.principal_xof,
        "weighbridge_or_warehouse_sha256": passport.weighbridge_or_warehouse_sha256,
        "journal_lines": list(passport.journal_lines),
    })
    return recomputed == passport.passport_sha256
