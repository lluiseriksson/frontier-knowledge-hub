# Sweep #6517 — Presburger Arithmetic With Power Predicates (`arXiv:2602.19602`, Cycle #485)

- **Date:** 2026-12-05
- **Paper:** *Axiomatizations of Presburger Arithmetic With Predicates For Powers*, `arXiv:2602.19602` (`math.LO / math.NT`)
- **Contribution:** [#6304 — `contributions/2026-12-05_presburger_powers_axioms/NOTE.md`](../contributions/2026-12-05_presburger_powers_axioms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6542` | **Lemma ID:** `LEM-2026-12-05-333315845`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `4e84ccecb6f0c8108608e307ade0dc6bcd889702a5e87212014b99dd9ac992a9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 42 dependent pairs (474 exponents) for Lemma thm:dependence and 360 base-modulus Carmichael orbits (7,365 omitted residues) across n <= 60.
Proved unconditional constructive completeness of Mann equations 3^b - 2^a = 1 and 2^a - 3^b = 1 in Lean 4.36.0 plus 2^a < 2^b < 4*2^a mod-3 dichotomy and Archimedean bracket uniqueness.
Caught 3 TeX errata in arXiv:2602.19602 (ordered.tex:118 y_2 vs v_2, axioms.tex:144 lcm product vs comma list, orderless.tex:28 g vs alpha) and reached 8,660 zero-axiom Lean theorems.
