# Sweep #8366 — Unitary Synthesis with a Unary Tracker (Clifford+T & QSD Volume) (`arXiv:2611.34740`, Cycle #586)

- **Date:** 2026-12-05
- **Paper:** *Unitary Synthesis with a Unary Tracker*, `arXiv:2611.34740` (`quant-ph / Quantum Circuit Synthesis`)
- **Contribution:** [#8082 — `contributions/2026-12-05_unary_tracker_unitary_synthesis/NOTE.md`](../contributions/2026-12-05_unary_tracker_unitary_synthesis/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8396` | **Lemma ID:** `LEM-2026-12-05-333315945`
- **Verification:** **CLEAN PASS** — 4,362/4,362 exact checks passed (`UNARY_GATE_CHECKS=4238`, `QSD_VOLUME_CHECKS=124`) (SHA-256 `3682157d4f5cd6730627a9666f1387a1227f352aef85476b800a0758f8a5ab9f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified CNOT Hamming-weight-1 lookup reversibility, Fredkin fold/restore invariants, direct `{00,10,01,11}` unary branch logic, and QSD geometric sums (`TOTAL_CHECKS=4362`).
- Verified 20 zero-axiom constructive Lean 4.36 theorems (`UnaryTrackerUnitarySynthesis`) proving exact QSD block/rotation counts and `(n+a)*N^2 <= 2*a*N^2` volume optimality.
