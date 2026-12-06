# Sweep #10897 — Decompleted Cyclosyntomic Regulator, Sulyma Cyclotomic Norms & First q-Polylogarithm Li_1^{(d)}(z)_q (`arXiv:2602.21894`, Cycle #900)

- **Date:** 2026-12-06
- **Paper:** *The cyclosyntomic regulator of a number field*, `arXiv:2602.21894` (`Cyclosyntomic Cohomology, Habiro Rings & q-Polylogarithms`)
- **Contribution:** [#10348 — `contributions/2026-12-06_bouis_gazda_cyclosyntomic_regulator/NOTE.md`](../contributions/2026-12-06_bouis_gazda_cyclosyntomic_regulator/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10927` | **Lemma ID:** `LEM-2026-12-06-333316259`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bouis_gazda_cyclosyntomic_regulator.py`, `-W error`, 247 exact Z[q] cyclotomic norm composition and Fraction q-polylogarithm checks, sha256 `57a0813f3666ff251887e5f0164cab666c944e810a9501d94a7959a3824cc528`) + Lean 4.36.0 (`BouisGazdaCyclosyntomicRegulator.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `57a0813f3666ff251887e5f0164cab666c944e810a9501d94a7959a3824cc528`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cyclosyntomic complex & first Chern class (Theorem theoremintrofirstChernclass): interpolates syntomic first Chern classes across all integers d >= 2 and specializes at d = p to q-prism syntomic cohomology.
- Explicit regulator & first q-polylogarithm (Theorems theoremintrocomputationfirstChernclass, theoremintrofirstpolylogarithm): computes c_1^{CycSyn}(1 - zeta) = -Li_1^{(d)}([zeta])_q via Sulyma-style cyclotomic norms.
