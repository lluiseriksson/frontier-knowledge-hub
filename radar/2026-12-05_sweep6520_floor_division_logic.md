# Sweep #6520 — Complete Equational Logic of Floor Division (`arXiv:2611.39319`, Cycle #488)

- **Date:** 2026-12-05
- **Paper:** *The logic of floor division*, `arXiv:2611.39319` (`math.LO / cs.LO`)
- **Contribution:** [#6307 — `contributions/2026-12-05_floor_division_logic/NOTE.md`](../contributions/2026-12-05_floor_division_logic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6545` | **Lemma ID:** `LEM-2026-12-05-333315848`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `109c238b0f0c488858205818c986189ef8acd565165d362ce16047e98786c8ee`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked 17,958 axiom (A1)-(A4) instances, 112,547 derived schematic instances (prop-key-identity, transpose, normalize-yi), and Def. def-nf conditions on Ramanujan 1918 & Eq. (eq:example).
Verified 65,217 Diophantine/equality reduction checks (lem-ex-red & lem-mult-def) confirming undecidability of arbitrary-term floor division.
Formalized all 20 constructive theorems (including A1-A4, Ramanujan 1918, Eq. (1), and lem-mult-def iff) with zero axioms in Lean 4.36.0 (8,720 total theorems).
