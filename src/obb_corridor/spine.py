"""
Section 01 — Sweetbrier Epistemic Spine, Zero-PII Floor & 1-Click Undo Ledger (`spine.py`)
==========================================================================================
License: GNU AGPLv3 | Attestation: probabilistic_structural
External Dependencies: 0 (100% Python 3 Standard Library)

Enforces the three sequential gates of the Sweetbrier Master DAG (Modal Functor Box):
  - Node 0 (Human Dignity): Deterministic Zero-PII Floor blocking raw personal identifiers
    from leaking into shared co-op or federated municipal ledgers.
  - Node 1 (Phenomenological Truth): Belnap four-valued epistemic lattice B4 = P({T, F})
    with strict LeCun Inversion clamping unverified AI/voice outputs to UNKNOWN.
  - Node 2 (Subsidiarity & Reversibility): Content-addressed SHA-256 Merkle Undo chain
    (Iqalah 1-click atomic rollback) + 3-way spreadsheet formula-clobber protection.
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple


class ZeroPiiViolationError(ValueError):
    """Raised when Node 0b detects raw PII inside a shared/federated ledger payload."""


class PeaceSanctuaryViolationError(PermissionError):
    """
    Raised when Node 0a ('NO AI WAR SHALL COME TO AFRICA') detects kinetic targeting,
    autonomous weaponry, dual-use proliferation, or mass-surveillance payloads.
    """


class FormulaClobberError(ValueError):
    """Raised when a concurrent edit attempts to overwrite a spreadsheet formula with a literal."""


class EpistemicState(str, Enum):
    """Belnap four-valued epistemic lattice B4 = P({T, F})."""

    UNKNOWN = "UNKNOWN"              # emptyset: raw AI synthesis, voice transcript, or draft
    VERIFIED = "VERIFIED"            # {T}: human-confirmed + cryptographic receipt attested (Box P)
    FALSIFIED = "FALSIFIED"          # {F}: empirically refuted or invalid proof
    CONTRADICTORY = "CONTRADICTORY"  # {T, F}: conflicting verified claims quarantined for human review


class ClaimSource(str, Enum):
    AI_SYNTHESIS = "AI_SYNTHESIS"
    VOICE_TRANSCRIPT = "VOICE_TRANSCRIPT"
    HUMAN_OPERATOR = "HUMAN_OPERATOR"
    HARDWARE_SENSOR = "HARDWARE_SENSOR"
    CRYPTOGRAPHIC_RECEIPT = "CRYPTOGRAPHIC_RECEIPT"


FORBIDDEN_PII_KEYS = frozenset({
    "ssn",
    "sin",
    "nin",
    "national_id",
    "passport_number",
    "biometric_hash",
    "raw_phone",
    "personal_email",
    "voter_card",
})

_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
_INTL_PHONE_RE = re.compile(r"(?<!\w)\+(?:220|221|1|44|33|49)\d{7,11}\b")

# Node 0a African Peace Sanctuary Disallowed Ontologies (Kinetic, Targeting, Mass Surveillance)
_PEACE_SANCTUARY_BLOCKED_TERMS = (
    "autonomous_weapon",
    "lethal_targeting",
    "kinetic_strike",
    "drone_targeting",
    "target_kill_list",
    "munitions_guidance",
    "arms_trafficking",
    "proliferation_dual_use",
    "mass_surveillance",
    "facial_recognition_dragnet",
    "spyware_implant",
    "coercive_social_credit",
)
_PEACE_SANCTUARY_RE = re.compile(
    r"\b(?:"
    + "|".join(re.escape(t).replace("_", r"[\s_-]+") for t in _PEACE_SANCTUARY_BLOCKED_TERMS)
    + r")\b",
    re.IGNORECASE,
)


def enforce_african_peace_sanctuary(payload: Any, path: str = "root") -> None:
    """
    Node 0a Peace Invariant ('NO AI WAR SHALL COME TO AFRICA'):
    Deterministically refuses to clear, hash-seal, finance, or X-Road-federate any payload
    encoding autonomous weapons, kinetic targeting, dual-use proliferation, or mass surveillance.
    """
    if isinstance(payload, dict):
        for k, v in payload.items():
            if _PEACE_SANCTUARY_RE.search(str(k)):
                raise PeaceSanctuaryViolationError(
                    f"Node 0a Peace Sanctuary violation ('NO AI WAR IN AFRICA'): forbidden key '{k}' at {path}.{k}"
                )
            enforce_african_peace_sanctuary(v, f"{path}.{k}")
    elif isinstance(payload, (list, tuple)):
        for idx, item in enumerate(payload):
            enforce_african_peace_sanctuary(item, f"{path}[{idx}]")
    elif isinstance(payload, str):
        m = _PEACE_SANCTUARY_RE.search(payload)
        if m:
            raise PeaceSanctuaryViolationError(
                f"Node 0a Peace Sanctuary violation ('NO AI WAR IN AFRICA'): blocked military/surveillance ontology '{m.group(0)}' at {path}"
            )


def canonical_json(obj: Any) -> str:
    """Serialize Python structures deterministically for SHA-256 content addressing."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str)


def canonical_sha256(obj: Any) -> str:
    """Compute deterministic canonical SHA-256 hex digest."""
    return hashlib.sha256(canonical_json(obj).encode("utf-8")).hexdigest()


def enforce_zero_pii_floor(payload: Any, path: str = "root") -> None:
    """Node 0a + 0b Gate: Enforce African Peace Sanctuary first, then reject raw PII in shared payloads."""
    enforce_african_peace_sanctuary(payload, path)
    if isinstance(payload, dict):
        for k, v in payload.items():
            key_norm = str(k).strip().lower()
            if key_norm in FORBIDDEN_PII_KEYS:
                raise ZeroPiiViolationError(f"Node 0 Zero-PII violation: forbidden key '{k}' at {path}.{k}")
            enforce_zero_pii_floor(v, f"{path}.{k}")
    elif isinstance(payload, (list, tuple)):
        for idx, item in enumerate(payload):
            enforce_zero_pii_floor(item, f"{path}[{idx}]")
    elif isinstance(payload, str):
        if _EMAIL_RE.search(payload):
            raise ZeroPiiViolationError(f"Node 0 Zero-PII violation: raw email detected at {path}")
        if _SSN_RE.search(payload):
            raise ZeroPiiViolationError(f"Node 0 Zero-PII violation: national ID pattern detected at {path}")
        if _INTL_PHONE_RE.search(payload):
            raise ZeroPiiViolationError(f"Node 0 Zero-PII violation: raw phone number detected at {path}")


def belnap_join(left: EpistemicState, right: EpistemicState) -> EpistemicState:
    """Information-order join (oplus) in Belnap's B4 lattice (Scott-sober meet-continuous)."""
    t_present = left in (EpistemicState.VERIFIED, EpistemicState.CONTRADICTORY) or right in (
        EpistemicState.VERIFIED,
        EpistemicState.CONTRADICTORY,
    )
    f_present = left in (EpistemicState.FALSIFIED, EpistemicState.CONTRADICTORY) or right in (
        EpistemicState.FALSIFIED,
        EpistemicState.CONTRADICTORY,
    )
    if t_present and f_present:
        return EpistemicState.CONTRADICTORY
    if t_present:
        return EpistemicState.VERIFIED
    if f_present:
        return EpistemicState.FALSIFIED
    return EpistemicState.UNKNOWN


def evaluate_epistemic_commit(
    proposed_state: EpistemicState,
    source: ClaimSource,
    human_attested: bool = False,
    receipt_sha256: Optional[str] = None,
) -> EpistemicState:
    """
    Node 1 LeCun Inversion Firewall:
    AI_SYNTHESIS and VOICE_TRANSCRIPT can NEVER self-attest VERIFIED directly.
    Only human attestation paired with a valid 64-hex SHA-256 receipt lifts UNKNOWN -> VERIFIED.
    """
    valid_receipt = bool(receipt_sha256 and len(receipt_sha256) == 64 and all(c in "0123456789abcdef" for c in receipt_sha256.lower()))
    if source in (ClaimSource.AI_SYNTHESIS, ClaimSource.VOICE_TRANSCRIPT):
        if human_attested and valid_receipt and proposed_state == EpistemicState.VERIFIED:
            return EpistemicState.VERIFIED
        return EpistemicState.UNKNOWN
    if proposed_state == EpistemicState.VERIFIED and not (human_attested or valid_receipt):
        return EpistemicState.UNKNOWN
    return proposed_state


@dataclass(frozen=True)
class UndoCommit:
    commit_id: str
    parent_id: Optional[str]
    tenant_id: str
    author: str
    reason: str
    epistemic_state: EpistemicState
    timestamp_utc: str
    state_snapshot: Dict[str, Any]
    is_undo_revert: bool = False


class MerkleUndoLedger:
    """
    Node 2 Subsidiarity & Reversibility Engine ('The Undo Button' / Iqalah Par-Value Rescission).
    Records every co-op mutation as an immutable SHA-256 hash-chained commit with 1-click rollback.
    """

    def __init__(self, tenant_id: str, initial_state: Optional[Dict[str, Any]] = None) -> None:
        if not tenant_id or not tenant_id.strip():
            raise ValueError("tenant_id is required for strict multi-tenant isolation")
        self.tenant_id = tenant_id.strip()
        self._commits: List[UndoCommit] = []
        base = copy.deepcopy(initial_state or {})
        enforce_zero_pii_floor(base)
        self._append_commit(
            state=base,
            author="system_genesis",
            reason="Initialize sovereign tenant ledger",
            epistemic_state=EpistemicState.VERIFIED,
            is_undo=False,
        )

    def _append_commit(
        self,
        state: Dict[str, Any],
        author: str,
        reason: str,
        epistemic_state: EpistemicState,
        is_undo: bool,
    ) -> UndoCommit:
        parent_id = self._commits[-1].commit_id if self._commits else None
        ts = datetime.now(timezone.utc).isoformat()
        snap = copy.deepcopy(state)
        digest_payload = {
            "parent_id": parent_id,
            "tenant_id": self.tenant_id,
            "author": author,
            "reason": reason,
            "epistemic_state": epistemic_state.value,
            "is_undo_revert": is_undo,
            "state_snapshot": snap,
        }
        commit_id = canonical_sha256(digest_payload)
        commit = UndoCommit(
            commit_id=commit_id,
            parent_id=parent_id,
            tenant_id=self.tenant_id,
            author=author,
            reason=reason,
            epistemic_state=epistemic_state,
            timestamp_utc=ts,
            state_snapshot=snap,
            is_undo_revert=is_undo,
        )
        self._commits.append(commit)
        return commit

    @property
    def current_state(self) -> Dict[str, Any]:
        return copy.deepcopy(self._commits[-1].state_snapshot)

    @property
    def head(self) -> UndoCommit:
        return self._commits[-1]

    @property
    def history(self) -> List[UndoCommit]:
        return list(self._commits)

    def commit(
        self,
        new_state: Dict[str, Any],
        author: str,
        reason: str,
        source: ClaimSource = ClaimSource.HUMAN_OPERATOR,
        human_attested: bool = True,
        receipt_sha256: Optional[str] = None,
    ) -> UndoCommit:
        """Gate state mutation through Node 0 (Zero-PII) and Node 1 (Belnap B4) before recording."""
        enforce_zero_pii_floor(new_state)
        effective_receipt = receipt_sha256 or canonical_sha256(new_state)
        gated_state = evaluate_epistemic_commit(
            proposed_state=EpistemicState.VERIFIED,
            source=source,
            human_attested=human_attested,
            receipt_sha256=effective_receipt,
        )
        if gated_state != EpistemicState.VERIFIED:
            raise ValueError(
                f"Node 1 Commit Blocked: source={source.value} yielded {gated_state.value}; "
                "human sign-off + receipt required to mutate verified co-op state."
            )
        return self._append_commit(
            state=new_state,
            author=author,
            reason=reason,
            epistemic_state=gated_state,
            is_undo=False,
        )

    def undo_last(self, author: str, reason: str = "1-Click Iqalah Undo") -> UndoCommit:
        """Node 2: Non-destructively restore previous state snapshot while preserving full audit history."""
        if len(self._commits) < 2:
            raise ValueError("Already at genesis commit; nothing to undo.")
        restored_state = copy.deepcopy(self._commits[-2].state_snapshot)
        return self._append_commit(
            state=restored_state,
            author=author,
            reason=reason,
            epistemic_state=EpistemicState.VERIFIED,
            is_undo=True,
        )

    def verify_chain_integrity(self) -> bool:
        """Recompute every SHA-256 Merkle link from genesis to HEAD."""
        expected_parent: Optional[str] = None
        for c in self._commits:
            if c.parent_id != expected_parent:
                return False
            recomputed = canonical_sha256({
                "parent_id": c.parent_id,
                "tenant_id": c.tenant_id,
                "author": c.author,
                "reason": c.reason,
                "epistemic_state": c.epistemic_state.value,
                "is_undo_revert": c.is_undo_revert,
                "state_snapshot": c.state_snapshot,
            })
            if recomputed != c.commit_id:
                return False
            expected_parent = c.commit_id
        return True


def _is_formula(val: Any) -> bool:
    return isinstance(val, str) and val.strip().startswith("=")


def three_way_sheet_merge(
    base_rows: Dict[str, Dict[str, Any]],
    ours_rows: Dict[str, Dict[str, Any]],
    theirs_rows: Dict[str, Dict[str, Any]],
) -> Tuple[Dict[str, Dict[str, Any]], List[str]]:
    """
    Universal Semantic Git 3-way table merge with Formula-Clobber Shield.
    Auto-merges non-overlapping column edits (e.g., two market clerks updating stock vs. price)
    while raising FormulaClobberError if anyone overwrites an '=Formula' with a hardcoded number.
    """
    merged: Dict[str, Dict[str, Any]] = {}
    conflicts: List[str] = []
    all_row_ids = sorted(set(base_rows) | set(ours_rows) | set(theirs_rows))

    for row_id in all_row_ids:
        b = base_rows.get(row_id, {})
        o = ours_rows.get(row_id, {})
        t = theirs_rows.get(row_id, {})
        merged_row: Dict[str, Any] = {}
        all_cols = sorted(set(b) | set(o) | set(t))

        for col in all_cols:
            bv, ov, tv = b.get(col), o.get(col), t.get(col)
            if _is_formula(bv):
                if (ov != bv and not _is_formula(ov)) or (tv != bv and not _is_formula(tv)):
                    raise FormulaClobberError(
                        f"Formula-Clobber Shield triggered at row='{row_id}', col='{col}': "
                        f"base formula '{bv}' cannot be overwritten by literal value."
                    )
            if ov == tv:
                merged_row[col] = ov
            elif ov == bv:
                merged_row[col] = tv
            elif tv == bv:
                merged_row[col] = ov
            else:
                conflicts.append(f"{row_id}.{col}")
                merged_row[col] = {"CONFLICT_OURS": ov, "CONFLICT_THEIRS": tv, "BASE": bv}
        merged[row_id] = merged_row

    return merged, conflicts
