# Sweep #18759 — Prawitz CIE/PE & Johansson Minimal-Intuitionistic PME/IME Equational Proofs in Type Theory (`arXiv:2612.06346`, Cycle #1642)

- **Date:** 2026-12-08
- **Paper:** *Ecumenical formal systems for classical, intuitionistic and minimal logic*, `arXiv:2612.06346` (`Mathematical Logic, Proof Theory & Constructive Type Theory (math.LO)`)
- **Contribution:** [#17492 — `contributions/2026-12-08_ecumenical_logic_systems/NOTE.md`](../contributions/2026-12-08_ecumenical_logic_systems/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18789` | **Lemma ID:** `LEM-2026-12-08-333317001`
- **Verification:** **CLEAN PASS** — python -W error verify_ecumenical_logic_systems.py -> CHECKS=13/13, OVERALL: ALL PASS; lean -DwarningAsError=true EcumenicalLogicSystems.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `c5bb640ffaff11a678e8a297a75cf1022427691ed44acf93b84f36211dea5840`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructive Init-only Lean 4 formalization of Johansson's Minimal Logic (Bot-parameterized without EFQ): proves Axiom 10 (A -> (~A ->_i B)), Modus Tollens, triple negation & Prawitz LEM ~(~A /\ ~~A)
Exact finite 3-element Heyting algebra separation proving intuitionistic LEM and DNE fail while ecumenical Prawitz disjC/impC counterparts remain universally valid
Exact 3-world Kripke countermodel proving (A -> (B \/ Bot)) holds at w0 while ((A -> B) \/ (A -> Bot)) fails in minimal logic without EFQ
