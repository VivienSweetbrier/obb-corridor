#!/usr/bin/env python3
"""
Deterministic + Adversarial Verification Suite & Node 0 Secret Scanner (`run_all_tests.py`)
===========================================================================================
Verifies all 8 sections of `obb-corridor` PLUS scans the entire repository tree to ensure
zero leaked credentials, zero .env files, and zero oversized binaries before GitHub push.
"""

from __future__ import annotations

import os
import re
import sys
import unittest
from decimal import Decimal
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from obb_corridor.ai_edge import (
    ComputeDecision,
    ComputeTier,
    SolarTelemetry,
    detect_canary_theft,
    evaluate_solar_compute_budget,
    inject_canary_honeypot,
    parse_african_trade_intent,
)
from obb_corridor.guillotine import (
    KomboTradeVertical,
    PowVerificationError,
    estimate_kombo_trade_quote,
    generate_pow_challenge,
    solve_pow_challenge,
    verify_pow_solution,
)
from obb_corridor.osusu_fiduciary import (
    FiduciaryComplianceError,
    OsusuRotatingCircle,
    create_murabaha_milestone_contract,
    settle_consortium_split_sheet,
)
from obb_corridor.peacemaking import (
    PEACEMAKING_MOTTO,
    allocate_core_stable_peace_dividend,
    evaluate_rumor_cooling_quorum,
    mediate_bantaba_sanankuya_compact,
    schedule_commons_peace_corridor,
)
from obb_corridor.queues_coldchain import (
    compute_explainable_asset_decay,
    match_coldchain_surplus,
    optimize_mgc_civic_queue,
)
from obb_corridor.senegambia_trade import (
    TradeDirection,
    issue_senegambia_corridor_passport,
    verify_corridor_passport,
)
from obb_corridor.severe_audit import (
    audit_ledger_wash_cycles,
    match_grants_for_enterprise,
    score_intermediary_anomalies,
)
from obb_corridor.solar_chassis import (
    authorize_hardware_relay,
    build_xroad_federated_headers,
    mint_palindromic_visual_token,
    verify_palindromic_visual_token,
)
from obb_corridor.spine import (
    ClaimSource,
    EpistemicState,
    FormulaClobberError,
    MerkleUndoLedger,
    PeaceSanctuaryViolationError,
    ZeroPiiViolationError,
    belnap_join,
    canonical_sha256,
    evaluate_epistemic_commit,
    three_way_sheet_merge,
)


class TestObbCorridorSuite(unittest.TestCase):
    def test_01_epistemic_spine_and_undo(self) -> None:
        # LeCun Inversion: AI_SYNTHESIS cannot self-attest VERIFIED without human sign-off + receipt
        clamped = evaluate_epistemic_commit(EpistemicState.VERIFIED, ClaimSource.AI_SYNTHESIS, human_attested=False)
        self.assertEqual(clamped, EpistemicState.UNKNOWN)

        # Belnap B4 conflict quarantine
        self.assertEqual(
            belnap_join(EpistemicState.VERIFIED, EpistemicState.FALSIFIED),
            EpistemicState.CONTRADICTORY,
        )

        # Zero-PII gate blocks raw emails & Gambian/Senegalese phone numbers
        ledger = MerkleUndoLedger("farato-shop-01", {"stock_bags": 50})
        with self.assertRaises(ZeroPiiViolationError):
            ledger.commit({"customer_contact": "leaked@example.com"}, author="clerk", reason="bad pii")
        with self.assertRaises(ZeroPiiViolationError):
            ledger.commit({"phone": "+2207712345"}, author="clerk", reason="bad phone")

        # 1-Click Iqalah Undo preserves full hash chain
        ledger.commit({"stock_bags": 0}, author="clerk", reason="Accidental wipe")
        self.assertEqual(ledger.current_state["stock_bags"], 0)
        ledger.undo_last(author="manager")
        self.assertEqual(ledger.current_state["stock_bags"], 50)
        self.assertTrue(ledger.verify_chain_integrity())

        # Formula-Clobber Shield
        base = {"r1": {"qty": 10, "price": 500, "total": "=qty*price"}}
        ours = {"r1": {"qty": 15, "price": 500, "total": "=qty*price"}}
        theirs_safe = {"r1": {"qty": 10, "price": 550, "total": "=qty*price"}}
        merged, conflicts = three_way_sheet_merge(base, ours, theirs_safe)
        self.assertEqual(conflicts, [])
        self.assertEqual(merged["r1"]["qty"], 15)
        self.assertEqual(merged["r1"]["price"], 550)

        theirs_clobber = {"r1": {"qty": 10, "price": 550, "total": 5500}}
        with self.assertRaises(FormulaClobberError):
            three_way_sheet_merge(base, ours, theirs_clobber)

    def test_02_african_intelligence_edge(self) -> None:
        # Mandinka + English code-switched utterance
        intent = parse_african_trade_intent("Feeroo 25 bags tiyoo 37500 dalasi")
        self.assertIn("Mandinka", intent.detected_languages)
        self.assertEqual(intent.intent_action, "SELL")
        self.assertEqual(intent.commodity_or_service, "GROUNDNUTS")
        self.assertEqual(intent.quantity, Decimal("25"))
        self.assertEqual(intent.unit_or_total_amount, Decimal("37500"))
        self.assertEqual(intent.epistemic_state, EpistemicState.UNKNOWN)

        # Solar duty-cycle governor during NAWEC grid outage
        blackout = SolarTelemetry(battery_soc_pct=22.0, solar_pv_watts=0.0, nawec_grid_online=False)
        self.assertEqual(
            evaluate_solar_compute_budget(blackout, ComputeTier.TRANSACTIONAL_LEDGER),
            ComputeDecision.EXECUTE_IMMEDIATELY,
        )
        self.assertEqual(
            evaluate_solar_compute_budget(blackout, ComputeTier.HEAVY_BATCH_SWARM),
            ComputeDecision.DEFER_UNTIL_SOLAR_PEAK,
        )

        # Canary Honeypot anti-scraper trap
        protected, wm = inject_canary_honeypot([{"town": "Brikama", "rate_gmd": 7500}])
        self.assertTrue(detect_canary_theft(protected, wm))
        self.assertFalse(detect_canary_theft([{"town": "Brikama", "rate_gmd": 7500}], wm))

    def test_03_senegambia_trade_clearing(self) -> None:
        wh_seal = canonical_sha256({"lot": "cashew-2026-seleti"})
        passport = issue_senegambia_corridor_passport(
            direction=TradeDirection.GAMBIA_TO_OHADA_EXPORT,
            gambian_entity_name="Kombo Agro Co-op",
            gambian_gra_tin="GM-TIN-101",
            ohada_entity_name="Dakar Cajou SARL",
            ohada_rccm_or_ninea="SN-DKR-2026-B-99",
            commodity_description="Raw Cashew Nuts (5 Tonnes)",
            principal_gmd=Decimal("250000.00"),
            fx_xof_per_gmd=Decimal("8.50"),
            weighbridge_or_warehouse_sha256=wh_seal,
        )
        self.assertTrue(verify_corridor_passport(passport))
        self.assertEqual(passport.principal_xof, "2125000.00")
        self.assertEqual(passport.customs_duty_pct, "0.00")

    def test_04_osusu_and_fiduciary(self) -> None:
        wh_seal = canonical_sha256({"invoice": "solar-panels-farato"})
        # Block riba > 0%
        with self.assertRaises(FiduciaryComplianceError):
            create_murabaha_milestone_contract(
                "Sponsor",
                "Family Enterprise",
                "Solar Kit",
                Decimal("100000"),
                Decimal("8000"),
                wh_seal,
                compounding_apr_pct=Decimal("18.00"),
            )
        # Block phantom invoice
        with self.assertRaises(FiduciaryComplianceError):
            create_murabaha_milestone_contract(
                "Sponsor",
                "Family Enterprise",
                "Solar Kit",
                Decimal("100000"),
                Decimal("8000"),
                wh_seal,
                is_synthetic_phantom_invoice=True,
            )

        mrb = create_murabaha_milestone_contract(
            "Diaspora Syndicate",
            "Farato Solar Co-op",
            "LiFePO4 Pack",
            Decimal("100000.00"),
            Decimal("5000.00"),
            wh_seal,
            installment_count=3,
        )
        self.assertEqual(sum(Decimal(x) for x in mrb.per_installment_gmd), Decimal("105000.00"))

        # Osusu round + 1-click undo
        circle = OsusuRotatingCircle("farato-kafo", ["M1", "M2", "M3"], Decimal("1000.00"))
        r1 = circle.record_round(1, "M1")
        self.assertEqual(r1["pot_disbursed_gmd"], "3000.00")
        circle.undo_last_round("M1")
        self.assertEqual(len(circle.ledger.current_state["completed_rounds"]), 0)

        # Split sheet penny conservation
        split = settle_consortium_split_sheet(
            "Odd Penny Project",
            Decimal("100.00"),
            Decimal("0.00"),
            [("A", Decimal("33.33")), ("B", Decimal("33.33")), ("C", Decimal("33.34"))],
        )
        self.assertEqual(
            sum(Decimal(a["payout_gmd"]) for a in split["allocations"]),
            Decimal("100.00"),
        )

    def test_05_guillotine_and_pow(self) -> None:
        chal = generate_pow_challenge("epoch-1", "brikama-borehole")
        nonce = solve_pow_challenge(chal)
        seen: set = set()
        self.assertTrue(verify_pow_solution(chal, nonce, seen))
        # Replay must raise PowVerificationError
        with self.assertRaises(PowVerificationError):
            verify_pow_solution(chal, nonce, seen)

        q = estimate_kombo_trade_quote("Brikama", KomboTradeVertical.BOREHOLE_SOLAR_WATER, Decimal("40"))
        self.assertEqual(q.platform_middleman_fee_gmd, "0.00")
        self.assertEqual(Decimal(q.total_gmd), Decimal("136000.00"))

    def test_06_severe_audit_grants_and_broker_shield(self) -> None:
        # Detect circular wash cycle A -> B -> C -> A where net balances look like 0.00
        wash = audit_ledger_wash_cycles([
            {"sender": "Org_A", "receiver": "Shell_B", "amount_gmd": "50000"},
            {"sender": "Shell_B", "receiver": "Shell_C", "amount_gmd": "50000"},
            {"sender": "Shell_C", "receiver": "Org_A", "amount_gmd": "50000"},
        ])
        self.assertFalse(wash.audit_passed_clean)
        self.assertGreaterEqual(wash.directed_wash_cycles_found, 1)

        # Grant matcher unlocks SIE Window 1 + UniPod + WIDU when TIN + USET + EU Diaspora present
        matched = match_grants_for_enterprise("solar", has_gra_tin=True, has_uset_academic_link=True, has_eu_diaspora_sponsor=True)
        codes = {g["code"] for g in matched}
        self.assertIn("MOHERST_SIE_W1", codes)
        self.assertIn("UNDP_UNIPOD_TIMBUKTOO", codes)
        self.assertIn("WIDU_AFRICA_GAMBIA", codes)
        self.assertIn("USADF_GRASSROOTS", codes)

        # Broker fraud scorer flags extreme rogue broker while sparing honest ones
        scored = score_intermediary_anomalies([
            {"broker_id": "HONEST_AGENCY_01", "total_cases": 100, "adverse_or_fraud_events": 2},
            {"broker_id": "HONEST_AGENCY_02", "total_cases": 80, "adverse_or_fraud_events": 1},
            {"broker_id": "PREDATORY_SCAM_BROKER", "total_cases": 60, "adverse_or_fraud_events": 24},
        ])
        flagged = {r["broker_id"] for r in scored if r["flagged_fdr_controlled"]}
        self.assertEqual(flagged, {"PREDATORY_SCAM_BROKER"})

    def test_07_queues_and_coldchain(self) -> None:
        rec = optimize_mgc_civic_queue("Brikama Clinic Triage", 22.0, 10.0, service_cv_squared=2.5, max_wait_minutes=12.0)
        self.assertGreaterEqual(rec.recommended_channels_c, 3)
        self.assertLessEqual(rec.expected_wait_minutes, 12.0)

        res = match_coldchain_surplus(
            [
                {"lot_id": "L_LATE", "produce_type": "FISH", "kg": "200", "hours_until_spoilage": 24},
                {"lot_id": "L_URGENT", "produce_type": "FISH", "kg": "150", "hours_until_spoilage": 6},
            ],
            [{"buyer_name": "Banjul Market Co-op", "produce_type": "FISH", "kg_needed": "180"}],
        )
        # FEFO must dispatch L_URGENT first!
        self.assertEqual(res["dispatches"][0]["lot_id"], "L_URGENT")
        self.assertEqual(res["dispatches"][0]["allocated_kg"], "150")
        self.assertEqual(res["total_matched_kg"], "180")

        decay = compute_explainable_asset_decay("SOLAR-INV-01", 20, 30.0, 40)
        self.assertGreaterEqual(decay["decay_score_0_1000"], 650)
        self.assertEqual(decay["status_band"], "CRITICAL_DISPATCH_TECHNICIAN")

    def test_08_solar_voice_and_xroad(self) -> None:
        r_hash = canonical_sha256({"tx": "brikama-cold-locker-09"})
        pal = mint_palindromic_visual_token(r_hash)
        self.assertTrue(verify_palindromic_visual_token(pal, r_hash))

        # Block unverified AI state from actuating physical hardware relay
        with self.assertRaises(PermissionError):
            authorize_hardware_relay("PI-01", EpistemicState.UNKNOWN, r_hash, 17, 30, "900.00", "fish crate")

        cmd = authorize_hardware_relay("PI-01", EpistemicState.VERIFIED, r_hash, 17, 30, "900.00", "fish crate", "Mandinka")
        self.assertTrue(cmd.authorized)
        self.assertIn("Abaraka", cmd.spoken_audio_text)

        headers, digest = build_xroad_federated_headers(
            "GM/COOP/FARATO-01/LEDGER",
            "GM/EDU/USET-UNIPOD/AUDIT",
            {"aggregate_crates": 120, "spoilage_prevented_kg": 450},
        )
        self.assertEqual(headers["X-OBB-Payload-SHA256"], digest)

    def test_09_repository_node0_secret_and_bloat_hygiene(self) -> None:
        """Scan every file in `obb-corridor` to guarantee 100% clean AGPLv3 GitHub readiness."""
        twilio_sid_re = re.compile(r"AC[0-9a-fA-F]{32}")
        for root, dirs, files in os.walk(REPO_ROOT):
            dirs[:] = [d for d in dirs if d not in {".git", "__pycache__", ".pytest_cache"}]
            for fname in files:
                fpath = Path(root) / fname
                # 1. No live .env files allowed (only .env.example)
                self.assertNotIn(fname, {".env", ".env.local"}, f"Forbidden env file found: {fpath}")
                # 2. No file > 5 MB allowed
                size_bytes = fpath.stat().st_size
                self.assertLess(size_bytes, 5 * 1024 * 1024, f"Oversized blob found: {fpath} ({size_bytes} B)")
                # 3. No Twilio Account SID patterns anywhere in repo
                if fpath.suffix in {".py", ".js", ".md", ".toml", ".json", ".html"}:
                    text = fpath.read_text(encoding="utf-8", errors="ignore")
                    self.assertIsNone(twilio_sid_re.search(text), f"Hardcoded Twilio SID leaked in {fpath}")

    def test_10_offline_pwa_csp_and_airgap_integrity(self) -> None:
        """Verify web/index.html is 100% air-gapped (`connect-src 'none'`, zero external scripts) and Charter exists."""
        pwa_path = REPO_ROOT / "web" / "index.html"
        manifest_path = REPO_ROOT / "web" / "manifest.json"
        charter_path = REPO_ROOT / "docs" / "lobbying" / "04_THE_BLACK_AI_BLOC_CHARTER.md"

        self.assertTrue(pwa_path.exists(), "Missing web/index.html")
        self.assertTrue(manifest_path.exists(), "Missing web/manifest.json")
        self.assertTrue(charter_path.exists(), "Missing 04_THE_BLACK_AI_BLOC_CHARTER.md")

        html = pwa_path.read_text(encoding="utf-8")
        self.assertIn("default-src 'none'", html)
        self.assertIn("connect-src 'none'", html)
        self.assertIsNone(re.search(r"<script[^>]+src=['\"]https?://", html, re.I), "External CDN script forbidden in air-gapped PWA")
        self.assertIsNone(re.search(r"<link[^>]+href=['\"]https?://", html, re.I), "External CDN stylesheet forbidden in air-gapped PWA")
        for lang_label in ("English", "Wolof", "Mandinka", "Français"):
            self.assertIn(lang_label, html)
        self.assertIn(PEACEMAKING_MOTTO, html)
        self.assertIn("NO AI WAR SHALL COME TO AFRICA", html)

    def test_11_african_peace_sanctuary_invariant(self) -> None:
        """Verify Node 0a ('NO AI WAR SHALL COME TO AFRICA') blocks kinetic, targeting, and surveillance payloads across all layers."""
        covenant_path = REPO_ROOT / "docs" / "lobbying" / "05_NO_AI_WAR_IN_AFRICA_PELINDABA_COVENANT.md"
        self.assertTrue(covenant_path.exists(), "Missing 05_NO_AI_WAR_IN_AFRICA_PELINDABA_COVENANT.md")

        ledger = MerkleUndoLedger("brikama-civic-node", {"status": "peaceful_commerce"})
        with self.assertRaises(PeaceSanctuaryViolationError):
            ledger.commit({"contract": "autonomous_weapon telemetry"}, author="rogue", reason="blocked")

        wh_seal = canonical_sha256({"lot": "test"})
        with self.assertRaises(PeaceSanctuaryViolationError):
            issue_senegambia_corridor_passport(
                direction=TradeDirection.OHADA_TO_GAMBIA_IMPORT,
                gambian_entity_name="Test Entity",
                gambian_gra_tin="GM-TIN-000",
                ohada_entity_name="Test SARL",
                ohada_rccm_or_ninea="SN-DKR-000",
                commodity_description="Facial recognition dragnet & mass surveillance kit",
                principal_gmd=Decimal("10000.00"),
                fx_xof_per_gmd=Decimal("8.50"),
                weighbridge_or_warehouse_sha256=wh_seal,
            )

        with self.assertRaises(PeaceSanctuaryViolationError):
            build_xroad_federated_headers(
                "GM/COOP/NODE-1",
                "GM/GOV/NODE-2",
                {"mission": "drone_targeting feed"},
            )

    def test_12_peacemaking_technology_primitives(self) -> None:
        """Verify all 4 active mathematical Peacemaking Technology primitives in Section 09."""
        # 1. Interval Graph Coloring: 3 overlapping windows -> chromatic number 2, zero collisions
        sched = schedule_commons_peace_corridor(
            "Farato Borehole & Grazing Corridor",
            [
                {"group_alias": "Women_Garden_A", "use_type": "Irrigation", "start_hour": 6.0, "end_hour": 10.0},
                {"group_alias": "Fula_Herd_B", "use_type": "Watering", "start_hour": 8.0, "end_hour": 11.0},
                {"group_alias": "Orchard_C", "use_type": "Irrigation", "start_hour": 10.5, "end_hour": 13.0},
            ],
        )
        self.assertTrue(sched.zero_overlap_verified)
        self.assertEqual(sched.minimum_corridor_lanes_chromatic, 2)

        # 2. Bantaba + Sanankuya Envy-Free Compact (Jallow <-> Bah)
        compact = mediate_bantaba_sanankuya_compact(
            "Crop-Boundary Repair",
            "Jallow Pastoralist Group",
            "Bah Horticulture Kafo",
            Decimal("10000.00"),
            Decimal("16000.00"),
            ["Alkalo_1", "Imam_2"],
        )
        self.assertTrue(compact.accord_reached)
        self.assertEqual(compact.settlement_gmd, "13000.00")
        self.assertEqual(compact.each_party_peace_surplus_gmd, "3000.00")
        self.assertIsNotNone(compact.sanankuya_bridge_invoked)

        # 3. Belnap B4 Rumor & Deepfake Cooling Quorum
        single_source = evaluate_rumor_cooling_quorum(
            "Viral unverified voice note",
            [{"community_council": "Council_A", "finding": "VERIFIED"}],
            min_distinct_communities=3,
        )
        self.assertEqual(single_source.belnap_epistemic_status, EpistemicState.UNKNOWN)

        conflict = evaluate_rumor_cooling_quorum(
            "Disputed checkpoint rumor",
            [
                {"community_council": "Council_A", "finding": "VERIFIED"},
                {"community_council": "Council_B", "finding": "FALSIFIED"},
            ],
        )
        self.assertEqual(conflict.belnap_epistemic_status, EpistemicState.CONTRADICTORY)
        self.assertEqual(conflict.cooling_freeze_hours, 24)

        # 4. Core-Stable Peace Dividend (Kombo <-> Casamance)
        div = allocate_core_stable_peace_dividend(
            "Kombo-Casamance Peace Corridor",
            Decimal("520000.00"),
            [
                ("Brikama", Decimal("140000.00")),
                ("Farato", Decimal("110000.00")),
                ("Ziguinchor", Decimal("135000.00")),
            ],
        )
        self.assertTrue(div["peace_strictly_beats_conflict_for_all"])
        self.assertEqual(
            sum(Decimal(a["total_peace_payout_gmd"]) for a in div["allocations"]),
            Decimal("520000.00"),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
