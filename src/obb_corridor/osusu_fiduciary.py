"""
Section 04 — Zero-Riba Osusu / Kafo Savings & Diaspora Fiduciary Engine (`osusu_fiduciary.py`)
==============================================================================================
License: GNU AGPLv3 | Attestation: probabilistic_structural
External Dependencies: 0 (100% Python 3 Standard Library)

Designed for The Gambia (~96% Muslim population, vibrant women's Osusu/Kafo rotating savings
groups, and high diaspora co-investment from Black America, the UK, and the EU via WIDU.africa):
  1. OsusuRotatingCircle: Tamper-evident rotating savings & credit ledger backed by
     `MerkleUndoLedger` (zero-interest community capital rotation + 1-click Iqalah Undo).
  2. MurabahaMilestoneContract: Asset-backed, zero-riba cost-plus procurement (blocks phantom
     synthetic invoices unless a physical warehouse/supplier SHA-256 receipt is attached).
  3. ConsortiumSplitSheet: Deterministic 100.00% revenue/patronage splitter implementing the
     One Big Consortium Charter & Mudarabah profit-sharing without penny rounding loss.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_EVEN
from typing import Any, Dict, List, Optional, Tuple

from .spine import MerkleUndoLedger, canonical_sha256, enforce_zero_pii_floor


class FiduciaryComplianceError(ValueError):
    """Raised when a contract violates zero-riba, anti-gharar, or tangible-asset rules."""


def _q2(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)


@dataclass(frozen=True)
class MurabahaContractReceipt:
    contract_id: str
    facility_type: str
    diaspora_or_grant_sponsor: str
    local_family_enterprise: str
    asset_description: str
    supplier_cost_gmd: str
    agreed_cost_plus_fee_gmd: str
    total_payable_gmd: str
    compounding_apr_pct: str
    warehouse_delivery_sha256: str
    installment_count: int
    per_installment_gmd: Tuple[str, ...]
    contract_sha256: str


def create_murabaha_milestone_contract(
    diaspora_or_grant_sponsor: str,
    local_family_enterprise: str,
    asset_description: str,
    supplier_cost_gmd: Decimal,
    agreed_cost_plus_fee_gmd: Decimal,
    warehouse_delivery_sha256: str,
    installment_count: int = 6,
    compounding_apr_pct: Decimal = Decimal("0.00"),
    is_synthetic_phantom_invoice: bool = False,
) -> MurabahaContractReceipt:
    """
    Create a Shariah- & Co-op-compliant Murabaha (transparent cost-plus) facility.
    Hard-blocks Riba (compounding APR > 0) and Soori (synthetic cash-out without physical goods).
    """
    if compounding_apr_pct != Decimal("0.00"):
        raise FiduciaryComplianceError(
            "Riba / Predatory Usury blocked: Murabaha facilities strictly enforce 0.00% compounding APR."
        )
    if is_synthetic_phantom_invoice or len(warehouse_delivery_sha256) != 64:
        raise FiduciaryComplianceError(
            "Soori / Phantom Invoice blocked: valid 64-hex physical supplier/warehouse SHA-256 receipt required."
        )
    if supplier_cost_gmd <= Decimal("0") or agreed_cost_plus_fee_gmd < Decimal("0"):
        raise ValueError("Supplier cost must be positive and agreed markup must be non-negative.")
    if installment_count < 1:
        raise ValueError("installment_count must be >= 1")

    enforce_zero_pii_floor({
        "sponsor": diaspora_or_grant_sponsor,
        "enterprise": local_family_enterprise,
        "asset": asset_description,
    })

    cost = _q2(supplier_cost_gmd)
    fee = _q2(agreed_cost_plus_fee_gmd)
    total = _q2(cost + fee)

    base_inst = (total / Decimal(installment_count)).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
    schedule = [base_inst for _ in range(installment_count)]
    residual = total - sum(schedule)
    schedule[-1] = _q2(schedule[-1] + residual)

    body = {
        "facility_type": "MURABAHA_TANGIBLE_COST_PLUS",
        "diaspora_or_grant_sponsor": diaspora_or_grant_sponsor,
        "local_family_enterprise": local_family_enterprise,
        "asset_description": asset_description,
        "supplier_cost_gmd": str(cost),
        "agreed_cost_plus_fee_gmd": str(fee),
        "total_payable_gmd": str(total),
        "compounding_apr_pct": "0.00",
        "warehouse_delivery_sha256": warehouse_delivery_sha256,
        "installment_count": installment_count,
        "per_installment_gmd": [str(x) for x in schedule],
    }
    digest = canonical_sha256(body)
    return MurabahaContractReceipt(
        contract_id=f"MRB-{digest[:10].upper()}",
        facility_type="MURABAHA_TANGIBLE_COST_PLUS",
        diaspora_or_grant_sponsor=diaspora_or_grant_sponsor,
        local_family_enterprise=local_family_enterprise,
        asset_description=asset_description,
        supplier_cost_gmd=str(cost),
        agreed_cost_plus_fee_gmd=str(fee),
        total_payable_gmd=str(total),
        compounding_apr_pct="0.00",
        warehouse_delivery_sha256=warehouse_delivery_sha256,
        installment_count=installment_count,
        per_installment_gmd=tuple(str(x) for x in schedule),
        contract_sha256=digest,
    )


def settle_consortium_split_sheet(
    project_name: str,
    gross_revenue_gmd: Decimal,
    declared_direct_costs_gmd: Decimal,
    member_shares_pct: List[Tuple[str, Decimal]],
) -> Dict[str, Any]:
    """
    One Big Consortium / Mudarabah Deterministic Split Sheet:
      1. Shares must sum to exactly 100.00%.
      2. Only declared direct costs on the sheet are deducted before splitting net surplus.
      3. Largest-remainder / final-slot cent adjustment guarantees sum(payouts) == net_distributable.
    """
    if gross_revenue_gmd < Decimal("0") or declared_direct_costs_gmd < Decimal("0"):
        raise ValueError("Revenue and declared costs must be non-negative.")
    if not member_shares_pct:
        raise ValueError("At least one syndicate member is required.")

    total_pct = sum(pct for _, pct in member_shares_pct)
    if _q2(total_pct) != Decimal("100.00"):
        raise FiduciaryComplianceError(f"Split Sheet shares must total 100.00%, got {total_pct}%")

    enforce_zero_pii_floor({"project": project_name, "members": [m for m, _ in member_shares_pct]})

    gross = _q2(gross_revenue_gmd)
    costs = _q2(declared_direct_costs_gmd)
    net = max(Decimal("0.00"), _q2(gross - costs))

    allocations: List[Dict[str, str]] = []
    running = Decimal("0.00")
    for idx, (member_role, pct) in enumerate(member_shares_pct):
        if idx == len(member_shares_pct) - 1:
            payout = _q2(net - running)
        else:
            payout = _q2(net * pct / Decimal("100"))
            running = _q2(running + payout)
        allocations.append({
            "member_role": member_role,
            "share_pct": str(_q2(pct)),
            "payout_gmd": str(payout),
        })

    sheet = {
        "project_name": project_name,
        "gross_revenue_gmd": str(gross),
        "declared_direct_costs_gmd": str(costs),
        "net_distributable_gmd": str(net),
        "allocations": allocations,
    }
    sheet["split_sheet_sha256"] = canonical_sha256(sheet)
    return sheet


class OsusuRotatingCircle:
    """
    Tamper-evident Osusu / Kafo rotating savings circle with 1-Click Undo (`MerkleUndoLedger`).
    Each round, every member contributes `contribution_gmd` and one designated member receives
    the full zero-riba pot (`N * contribution_gmd`).
    """

    def __init__(self, circle_id: str, member_aliases: List[str], contribution_gmd: Decimal) -> None:
        if len(member_aliases) < 2:
            raise ValueError("An Osusu circle requires at least 2 members.")
        if contribution_gmd <= Decimal("0"):
            raise ValueError("contribution_gmd must be positive.")
        enforce_zero_pii_floor(member_aliases)

        self.circle_id = circle_id
        self.members = list(member_aliases)
        self.contribution_gmd = _q2(contribution_gmd)
        self.ledger = MerkleUndoLedger(
            tenant_id=f"osusu:{circle_id}",
            initial_state={
                "circle_id": circle_id,
                "members": list(member_aliases),
                "contribution_gmd": str(self.contribution_gmd),
                "completed_rounds": [],
            },
        )

    def record_round(self, round_number: int, treasurer_alias: str, override_recipient: Optional[str] = None) -> Dict[str, Any]:
        state = self.ledger.current_state
        expected_round = len(state["completed_rounds"]) + 1
        if round_number != expected_round:
            raise ValueError(f"Expected round {expected_round}, got {round_number}")

        default_recipient = self.members[(round_number - 1) % len(self.members)]
        recipient = override_recipient or default_recipient
        if recipient not in self.members:
            raise ValueError(f"Recipient '{recipient}' is not a member of circle '{self.circle_id}'")

        pot_gmd = _q2(self.contribution_gmd * Decimal(len(self.members)))
        round_entry = {
            "round_number": round_number,
            "recipient": recipient,
            "pot_disbursed_gmd": str(pot_gmd),
            "per_member_gmd": str(self.contribution_gmd),
            "riba_interest_gmd": "0.00",
        }
        state["completed_rounds"].append(round_entry)
        commit = self.ledger.commit(
            new_state=state,
            author=treasurer_alias,
            reason=f"Osusu round {round_number} disbursed to {recipient}",
        )
        return {"commit_id": commit.commit_id, **round_entry}

    def undo_last_round(self, treasurer_alias: str) -> str:
        commit = self.ledger.undo_last(author=treasurer_alias, reason="Iqalah 1-Click Osusu Round Undo")
        return commit.commit_id
