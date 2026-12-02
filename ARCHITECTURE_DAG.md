# `obb-corridor` — Architectural Blueprint & Sweetbrier Master DAG

**System:** `OBB Corridor` (*AI = African Intelligence* — Companion Repository to `VivienSweetbrier/one-big-backend`)  
**License:** GNU Affero General Public License v3.0 (`AGPL-3.0-or-later`)  
**Attestation:** `probabilistic_structural` | **Categorical Modal Functor:** $\Box : \mathcal{C} \to \mathcal{C}$ (`Node 0` $\to$ `Node 1` $\to$ `Node 2`)

---

## 1. Master Architecture Flowchart (8 Core Sections + Governance Gates)

Every input entering `obb-corridor`—whether spoken Wolof/Mandinka/Pulaar/English voice intents, WhatsApp/USSD calculator quotes, cross-border Casamance–Brikama invoices, *Osusu* savings rounds, or diaspora `Murabaha` milestones—traverses the deterministic **Sweetbrier Master DAG** before mutating SQLite/ledger state or actuating physical solar relays:

```mermaid
flowchart TD
    subgraph S02["Section 02: African Intelligence Edge (ai_edge.py)"]
        LANG["Multilingual Intent & Numeral Parser\n(English, Wolof, Mandinka, Pulaar, Jola, French)"]
        SLM["Local SLM / Ollama Bridge + Canary Honeypot\n(Zero-USD Cloud Drain, Scraper Trap)"]
        SOLAR["NAWEC / LiFePO4 Solar Compute Governor\n(Defer Heavy Batch to SOC >= 65%, Keep Ledger < 2W)"]
        LANG --> SLM
        SOLAR --> SLM
    end

    subgraph S05["Section 05: Anti-Aggregator Guillotine (guillotine.py)"]
        CALC["Kombo South Multi-Trade Quote Engine\n(Solar + LiFePO4, Borehole, Diaspora Build, Cold Storage)"]
        POW["Sovereign #OV Fine-Grained PoW\n(Zero-CAPTCHA Anti-Sybil Verification)"]
        CALC --> POW
    end

    subgraph S01["Section 01: Sweetbrier Epistemic Spine & Undo (spine.py)"]
        N0P["Node 0a Peace Sanctuary Gate: NO AI WAR IN AFRICA\n(Hard-Blocks Kinetic, Targeting, Mass-Surveillance & Dual-Use Payloads)"]
        N0["Node 0b Dignity Gate: Zero-PII Scrubber\n(Strips National IDs, Biometrics, Raw Phones/Emails)"]
        N1["Node 1 Gate: Belnap B4 Lattice Firewall\n(Clamps AI_SYNTHESIS -> UNKNOWN; Quarantines Conflicts -> TOP)"]
        N2["Node 2 Gate: Content-Addressed Merkle Undo\n(SHA-256 Chain + 1-Click Iqalah Par-Value Rollback)"]
        N0P --> N0 --> N1 --> N2
    end

    subgraph CoreSections["Sovereign Economic, Civic & Peacemaking Sections (03, 04, 06, 07, 09)"]
        S03["Section 03: Senegambia Trade Clearing (senegambia_trade.py)\nGMD Common-Law <-> 17-State OHADA SYSCOHADA XOF + ISO-20022 TWIFT"]
        S04["Section 04: Osusu & Diaspora Fiduciary (osusu_fiduciary.py)\nZero-Riba Osusu/Kafo Pot + Murabaha, Ijarah, Mudarabah Split Sheets"]
        S06["Section 06: SevereAudit & Grant Radar (severe_audit.py)\n2Cob Cycle Genus b1 Wash-Flow Detector + Gambia/USADF/WIDU Registry"]
        S07["Section 07: Civic Queues & Cold-Chain (queues_coldchain.py)\nHeavy-Tailed M/G/c Ferry/Clinic Optimizer + 0-1000 Decay + Surplus Match"]
        S09["Section 09: Peacemaking Technology (peacemaking.py)\nBantaba/Sanankuya Mediation + Farmer-Herder De-Confliction + Rumor Brake + Core Peace Dividend"]
    end

    subgraph S08["Section 08: Solar Voice & X-Road Chassis (solar_chassis.py)"]
        UVE["Palindromic Emoji Visual Receipt (UVE)\n(Zero-Literacy Tamper-Evident Check)"]
        VOICE["Oracle_Pi Relay & Local Voice Script\n(PAYGO Cold-Locker / Solar Relay + Wolof/Mandinka/EN Audio)"]
        XROAD["NIIS X-Road Federated Sidecar Envelope\n(Village-to-Village Sync, Zero Central Payload Honeypot)"]
        UVE --> VOICE
        VOICE --> XROAD
    end

    SLM --> N0
    POW --> N0
    N2 --> S03
    N2 --> S04
    N2 --> S06
    N2 --> S07
    N2 --> S09
    S03 --> S08
    S04 --> S06
    S07 --> S08
    S09 --> S08
```

---

## 1b. Section 09 Peacemaking Technology Sub-DAG (`N🅾 🅰ℹ W🅰® SH🅰LL C🅾ⓂE 2️⃣ 🅰F®ℹC🅰`)

```mermaid
flowchart LR
    Motto["Motto & Root Invariant:\nN🅾 🅰ℹ W🅰® SH🅰LL C🅾ⓂE 2️⃣ 🅰F®ℹC🅰"] --> P1["1. Commons & Transhumance Router\n(Interval Graph Coloring: 0 Farmer-Herder Collisions, 0 GPS Spying)"]
    Motto --> P2["2. Bantaba & Sanankuya Mediator\n(1236 Manden Kinship + Knaster Envy-Free Bilateral Accord + Iqalah)"]
    Motto --> P3["3. Belnap B4 Rumor & Deepfake Brake\n(Multi-Community Quorum Freeze Stopping WhatsApp Incitement)"]
    Motto --> P4["4. Core-Stable Peace Dividend\n(Game-Theory Proof: Cooperation Strictly Beats Conflict for Every Village)"]
    P1 --> Seal["SHA-256 Peace Compact + 7-Glyph Palindrome + Spoken Wolof/Mandinka/Pulaar"]
    P2 --> Seal
    P3 --> Seal
    P4 --> Seal
```

---

## 2. State Transition & Epistemic Lattice Rules (`Belnap B4`)

```mermaid
stateDiagram-v2
    [*] --> UNKNOWN: Raw AI / Voice / Unconfirmed Draft
    UNKNOWN --> VERIFIED: Human Sign-Off + SHA-256 Receipt Proof (Box Lifted)
    UNKNOWN --> FALSIFIED: Failed Audit / Invalid PoW / Disputed Quote
    VERIFIED --> CONTRADICTORY: Conflicting Verified Claim Joined (B4 Top Quarantine)
    FALSIFIED --> CONTRADICTORY: Conflicting Verified Claim Joined
    VERIFIED --> ROLLED_BACK: 1-Click Undo / Bilateral Iqalah Rescission (Node 2)
```

---

## 3. Repository Layout (`src/obb_corridor/` + `edge/` + `docs/lobbying/`)

- `src/obb_corridor/` — **100% Zero-Dependency Python 3.10+ Standard Library Core**:
  1. `spine.py` — Section 01: Zero-PII guard, Belnap $B_4$ epistemic commit firewall, `SHA-256` Merkle Undo ledger & spreadsheet formula-clobber shield.
  2. `ai_edge.py` — Section 02: *African Intelligence* multilingual parser (`Wolof`, `Mandinka`, `Pulaar`, `English`, `French`), local Ollama/SLM structured prompt builder, Canary Honeypot injector, and Solar/LiFePO4 compute governor.
  3. `senegambia_trade.py` — Section 03: Gambian `GMD` Common-Law $\leftrightarrow$ `OHADA / SYSCOHADA Révisé` (`XOF`) dual-journal mapper + offline `ISO-20022` (`pain.001` / `pacs.008` / `camt.053`) corridor passport.
  4. `osusu_fiduciary.py` — Section 04: *Osusu / Kafo* rotating savings ledger + Zero-*Riba* `Murabaha`, `Ijarah`, `Mudarabah`, and `One Big Consortium` diaspora split-sheet clearing.
  5. `guillotine.py` — Section 05: Kombo South instant multi-trade estimator (Solar, Borehole, Diaspora Build, Cold Room) + Fine-Grained `#OV` Proof-of-Work anti-spam + direct lead router.
  6. `severe_audit.py` — Section 06: `2Cob` / Graph Betti-1 ($\beta_1$) circular wash-flow detector, broker anomaly FDR scorer, and pre-seeded Gambia/Diaspora Grant Radar (`SIE Fund`, `NRIF`, `UNDP UniPod`, `WIDU.africa`, `GIEPA`, `USADF`).
  7. `queues_coldchain.py` — Section 07: Heavy-tailed $M/G/c$ queue capacity optimizer (Banjul–Barra ferry, Brikama clinics), Brikama–Casamance cold-chain surplus matcher, and `[0, 1000]` linear asset decay scorer.
  8. `solar_chassis.py` — Section 08: Palindromic emoji visual receipts (`UVE`), `Oracle_Pi` PAYGO hardware relay + multilingual voice announcer, and NIIS `X-Road` federated envelope builder.
  9. `cli.py` — Unified CLI (`python -m obb_corridor --demo-corridor` / `--self-test` / `--list-grants` / `--export-audit`).
- `edge/cloudflare_guillotine_worker.js` — Zero-cost Cloudflare Worker edge router with zero hardcoded secrets (`env.*` only).
- `docs/lobbying/` — Ministerial, University (`USET / UniPod`), and Transatlantic Black American / African Diaspora Sixth-Region Lobbying Dossiers.
- `tests/run_all_tests.py` — Deterministic + adversarial regression suite across all 8 sections + automated Node 0 secret scanner.
