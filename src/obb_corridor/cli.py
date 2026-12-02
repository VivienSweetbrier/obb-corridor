"""
Unified CLI Showcase for `obb-corridor` (`AI = African Intelligence`)
=====================================================================
Run:
    PYTHONPATH=src python -m obb_corridor --demo-corridor
    PYTHONPATH=src python -m obb_corridor --list-grants
"""

from __future__ import annotations

import argparse
import json
from decimal import Decimal

from .ai_edge import (
    ComputeTier,
    SolarTelemetry,
    evaluate_solar_compute_budget,
    inject_canary_honeypot,
    parse_african_trade_intent,
)
from .guillotine import (
    KomboTradeVertical,
    estimate_kombo_trade_quote,
    generate_pow_challenge,
    solve_pow_challenge,
    verify_pow_solution,
)
from .osusu_fiduciary import (
    OsusuRotatingCircle,
    create_murabaha_milestone_contract,
    settle_consortium_split_sheet,
)
from .peacemaking import (
    PEACEMAKING_MOTTO,
    allocate_core_stable_peace_dividend,
    evaluate_rumor_cooling_quorum,
    mediate_bantaba_sanankuya_compact,
    schedule_commons_peace_corridor,
)
from .queues_coldchain import (
    compute_explainable_asset_decay,
    match_coldchain_surplus,
    optimize_mgc_civic_queue,
)
from .senegambia_trade import (
    TradeDirection,
    issue_senegambia_corridor_passport,
    verify_corridor_passport,
)
from .severe_audit import (
    GAMBIA_CORRIDOR_GRANTS,
    audit_ledger_wash_cycles,
    match_grants_for_enterprise,
)
from .solar_chassis import authorize_hardware_relay
from .spine import EpistemicState, canonical_sha256


def run_demo_corridor() -> None:
    print("=" * 78)
    print("  OBB CORRIDOR — SOVEREIGN AFRICAN INTELLIGENCE (AI) LIVE SHOWCASE")
    print("  Corridor: Farato <-> Brikama (USET/UniPod) <-> Seleti <-> Casamance/Dakar")
    print("  License: GNU AGPLv3 | Attestation: probabilistic_structural")
    print("=" * 78)

    # 1. Multilingual African Intelligence Edge + Solar Duty-Cycle Governor
    utterance = "Jaay 40 crates jen cold storage 3600 dalasi"
    intent = parse_african_trade_intent(utterance)
    solar = SolarTelemetry(battery_soc_pct=28.0, solar_pv_watts=10.0, nawec_grid_online=False)
    ledger_decision = evaluate_solar_compute_budget(solar, ComputeTier.TRANSACTIONAL_LEDGER)
    batch_decision = evaluate_solar_compute_budget(solar, ComputeTier.HEAVY_BATCH_SWARM)
    print(f"\n[02 African Intelligence] Utterance: '{utterance}'")
    print(f"    Languages: {intent.detected_languages} | Action: {intent.intent_action} | "
          f"Sector: {intent.commodity_or_service} | Epistemic Gate: {intent.epistemic_state.value}")
    print(f"    NAWEC Blackout Test (SOC=28%): Ledger={ledger_decision.value} | Batch={batch_decision.value}")

    # 2. Kombo South Anti-Aggregator Quote + Sovereign PoW
    chal = generate_pow_challenge("2026-11-30", "farato-solar-quote")
    nonce = solve_pow_challenge(chal)
    pow_ok = verify_pow_solution(chal, nonce)
    quote = estimate_kombo_trade_quote(
        locality="Farato-Brikama Highway",
        vertical=KomboTradeVertical.SOLAR_LIFEPO4_MICROGRID,
        units=Decimal("5"),
    )
    _, canary_hash = inject_canary_honeypot([{"town": "Farato", "solar_kw_gmd": "56000.00"}])
    print(f"\n[05 Guillotine Quote] 5 kW Hybrid Solar + LiFePO4 in Farato: {quote.total_gmd} GMD "
          f"(~${quote.approx_usd} USD / €{quote.approx_eur} EUR) | Middleman Fee: {quote.platform_middleman_fee_gmd} GMD")
    print(f"    Sovereign #OV PoW Verified: {pow_ok} (nonce={nonce}) | Canary Watermark: {canary_hash[:14]}...")

    # 3. Zero-Riba Murabaha Diaspora Co-Investment + Osusu Savings Circle + Undo
    wh_hash = canonical_sha256({"warehouse": "Brikama Solar Depot", "serials": ["LFP-01", "INV-5KW"]})
    murabaha = create_murabaha_milestone_contract(
        diaspora_or_grant_sponsor="Atlanta-Banjul Diaspora Syndicate & WIDU Co-Match",
        local_family_enterprise="Farato Family Pillar 1 Solar Co-op",
        asset_description="5kW Hybrid Inverter + 10kWh LiFePO4 Bank",
        supplier_cost_gmd=Decimal("242500.00"),
        agreed_cost_plus_fee_gmd=Decimal("24250.00"),
        warehouse_delivery_sha256=wh_hash,
        installment_count=6,
    )
    osusu = OsusuRotatingCircle("brikama-women-kafo", ["Awa_Garden", "Mariama_Fish", "Fatou_Cashew"], Decimal("2500.00"))
    r1 = osusu.record_round(1, treasurer_alias="Awa_Garden")
    split = settle_consortium_split_sheet(
        "USET UniPod Grant Preparation Batch",
        gross_revenue_gmd=Decimal("72000.00"),
        declared_direct_costs_gmd=Decimal("12000.00"),
        member_shares_pct=[
            ("Family_Pillar_3_Bureau", Decimal("50.00")),
            ("USET_Student_Maintainers", Decimal("35.00")),
            ("Kombo_Commons_Reserve", Decimal("15.00")),
        ],
    )
    print(f"\n[04 Zero-Riba Fiduciary] Murabaha ID: {murabaha.contract_id} | APR: {murabaha.compounding_apr_pct}% | "
          f"6x {murabaha.per_installment_gmd[0]} GMD")
    print(f"    Osusu Round 1 Pot: {r1['pot_disbursed_gmd']} GMD -> {r1['recipient']} (1-Click Undo Ready)")
    print(f"    Consortium Split Net: {split['net_distributable_gmd']} GMD across 3 countersignatories")

    # 4. Senegambia Cross-Border Trade Clearing (Brikama <-> Ziguinchor/Dakar)
    passport = issue_senegambia_corridor_passport(
        direction=TradeDirection.GAMBIA_TO_OHADA_EXPORT,
        gambian_entity_name="Brikama Cold-Chain & Agro Co-op Ltd",
        gambian_gra_tin="GM-TIN-2026-8841",
        ohada_entity_name="Societe Casamance Froid SARL (Ziguinchor)",
        ohada_rccm_or_ninea="SN-ZIG-2026-B-419",
        commodity_description="2.5 Tonnes Solar-Chilled Horticulture & Smoked Bonga Fish",
        principal_gmd=Decimal("185000.00"),
        fx_xof_per_gmd=Decimal("8.50"),
        weighbridge_or_warehouse_sha256=wh_hash,
    )
    print(f"\n[03 Senegambia Passport] ID: {passport.passport_id} | Valid Seal: {verify_corridor_passport(passport)}")
    print(f"    Dual Book: {passport.principal_gmd} GMD <-> {passport.principal_xof} XOF (SYSCOHADA 521/702) | "
          f"ECOWAS ETLS Duty: {passport.customs_duty_pct}%")

    # 5. SevereAudit Wash-Flow Check + Grant Matcher
    clean_audit = audit_ledger_wash_cycles([
        {"sender": "SIE_Fund_Escrow", "receiver": "USET_Lab_Account", "amount_gmd": "500000.00"},
        {"sender": "USET_Lab_Account", "receiver": "Solar_Hardware_Vendor", "amount_gmd": "380000.00"},
        {"sender": "USET_Lab_Account", "receiver": "Student_Stipend_Pool", "amount_gmd": "120000.00"},
    ])
    grants = match_grants_for_enterprise(
        sector="solar",
        has_gra_tin=True,
        has_uset_academic_link=True,
        has_eu_diaspora_sponsor=True,
    )
    print(f"\n[06 SevereAudit & Grants] Certificate {clean_audit.certificate_id}: "
          f"Directed Wash Cycles={clean_audit.directed_wash_cycles_found} | Clean={clean_audit.audit_passed_clean}")
    print(f"    Matched Grants for Formalized USET+Diaspora Solar Co-op: {len(grants)} programs "
          f"({', '.join(g['code'] for g in grants)})")

    # 6. Civic Queue (Banjul-Barra Ferry) + Cold-Chain Surplus + Asset Decay + Voice Relay
    ferry_q = optimize_mgc_civic_queue(
        facility_name="Banjul-Barra Ferry Commercial Vehicle Lanes",
        arrival_rate_per_hr=18.0,
        service_rate_per_channel_hr=8.0,
        service_cv_squared=2.4,
        max_wait_minutes=15.0,
    )
    cold_match = match_coldchain_surplus(
        surplus_lots=[
            {"lot_id": "LOT-FARATO-01", "produce_type": "MANGO", "kg": "450", "hours_until_spoilage": 14, "origin": "Farato Women Garden"},
            {"lot_id": "LOT-BRIKAMA-02", "produce_type": "MANGO", "kg": "300", "hours_until_spoilage": 36, "origin": "Brikama Orchard"},
        ],
        buyer_demands=[{"buyer_name": "Senegambia Eco-Lodge Kitchens", "produce_type": "MANGO", "kg_needed": "600"}],
    )
    decay = compute_explainable_asset_decay("BRIKAMA-COLDROOM-COMPRESSOR-01", 3, 4.0, 5)
    relay = authorize_hardware_relay(
        node_id="ORACLE-PI-BRIKAMA-01",
        epistemic_state=EpistemicState.VERIFIED,
        receipt_sha256=passport.passport_sha256,
        gpio_relay_channel=17,
        unlock_seconds=45,
        amount_gmd="3600.00",
        item_summary="40 crates solar cold locker",
        language="Wolof",
    )
    print(f"\n[07 Civic Queue & Cold-Chain] {ferry_q.facility_name}: Optimal Channels c*={ferry_q.recommended_channels_c} "
          f"(rho={ferry_q.utilization_rho}, E[Wait]={ferry_q.expected_wait_minutes} min)")
    print(f"    FEFO Cold-Chain Matched: {cold_match['total_matched_kg']} kg | Compressor Decay: "
          f"{decay['decay_score_0_1000']}/1000 ({decay['status_band']})")
    print(f"\n[08 Solar Voice Chassis] Palindromic Seal: {relay.visual_palindrome}")
    print(f"    Spoken Wolof Audio: \"{relay.spoken_audio_text}\"")

    # 7. Section 09: Sovereign Peacemaking Technology
    commons = schedule_commons_peace_corridor(
        "Kombo South Dry-Season Borehole & Grazing Zone",
        [
            {"group_alias": "Farato_Women_Horticulture", "use_type": "Irrigation", "start_hour": 6.0, "end_hour": 10.0},
            {"group_alias": "Fula_Pastoralist_Herd_A", "use_type": "Cattle_Watering", "start_hour": 8.0, "end_hour": 11.5},
            {"group_alias": "Brikama_Orchard_Coop", "use_type": "Irrigation", "start_hour": 10.5, "end_hour": 14.0},
        ],
    )
    compact = mediate_bantaba_sanankuya_compact(
        dispute_topic="Dry-Season Garden Boundary Fence Repair",
        claimant_lineage_or_group="Bah Women's Garden Kafo",
        respondent_lineage_or_group="Jallow Pastoralist Herders",
        claimant_walkaway_floor_gmd=Decimal("12000.00"),
        respondent_max_ceiling_gmd=Decimal("18000.00"),
        elder_witnesses=["Alkalo_Farato", "Imam_Brikama", "Kafo_Elder_Awa"],
    )
    rumor = evaluate_rumor_cooling_quorum(
        "Viral unverified voice note claiming border road closure",
        [
            {"community_council": "Brikama_Youth_Council", "finding": "VERIFIED"},
            {"community_council": "Seleti_Elder_Council", "finding": "FALSIFIED"},
        ],
    )
    dividend = allocate_core_stable_peace_dividend(
        "Brikama <-> Seleti <-> Ziguinchor Shared Cold-Chain Peace Corridor",
        total_peace_corridor_surplus_gmd=Decimal("520000.00"),
        community_autarky_floors=[
            ("Brikama_Market_Kafo", Decimal("140000.00")),
            ("Farato_Solar_Hub", Decimal("110000.00")),
            ("Ziguinchor_Casamance_Coop", Decimal("135000.00")),
        ],
    )
    print(f"\n[09 Peacemaking Tech] {PEACEMAKING_MOTTO}")
    print(f"    Commons Router: {commons.minimum_corridor_lanes_chromatic} conflict-free lanes (Zero Overlap={commons.zero_overlap_verified}, 0 GPS spyware)")
    print(f"    Bantaba Accord {compact.compact_id}: Settled @ {compact.settlement_gmd} GMD (+{compact.each_party_peace_surplus_gmd} GMD each)")
    print(f"    Rumor Brake: {rumor.belnap_epistemic_status.value} -> {rumor.action_directive} ({rumor.cooling_freeze_hours}h)")
    print(f"    Peace Dividend: +{dividend['net_peace_dividend_gmd']} GMD bonus | Core-Stable={dividend['peace_strictly_beats_conflict_for_all']}")
    print("=" * 78)


def main() -> None:
    parser = argparse.ArgumentParser(description="OBB Corridor — Sovereign African Intelligence CLI")
    parser.add_argument("--demo-corridor", action="store_true", help="Run full 8-section Farato-Brikama-Casamance showcase")
    parser.add_argument("--list-grants", action="store_true", help="Print pre-seeded Gambia & Diaspora grant registry as JSON")
    args = parser.parse_args()

    if args.list_grants:
        print(json.dumps(list(GAMBIA_CORRIDOR_GRANTS), indent=2))
    else:
        run_demo_corridor()


if __name__ == "__main__":
    main()
