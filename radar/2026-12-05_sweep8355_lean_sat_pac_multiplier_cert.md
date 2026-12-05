# Sweep #8355 — Composing SAT & Algebraic Multiplier Certificates (`arXiv:2611.37210`, Cycle #574)

- **Date:** 2026-12-05
- **Paper:** *Composing SAT and Algebraic Certificates in Lean for End-to-End Circuit Verification*, `arXiv:2611.37210` (`Formal Verification / Hardware Circuit Verification / Proof Certificates (Lean 4 + PAC + LRAT)`)
- **Contribution:** [#8071 — `contributions/2026-12-05_lean_sat_pac_multiplier_cert/NOTE.md`](../contributions/2026-12-05_lean_sat_pac_multiplier_cert/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8385` | **Lemma ID:** `LEM-2026-12-05-333315934`
- **Verification:** **CLEAN PASS** — verify_lean_sat_pac_multiplier_cert.py + LeanSatPacMultiplierCert.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `1da2121b5e294877981108573c33c4d95b27509d6d0d9ad6e127aebf26e8c8c3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 5-obligation decomposition (Prop. 1): uniting PAC validity (O3) with AIGER parsing (O1), gate/LRAT axioms (O2), partial-product specification equivalence (O4), and mod-2^(2n) lifting (O5) for both AMulet2 and TalisMan2.
Confirmed exact AIG polynomial identities, full-adder guessed relation 2c+u=x+y+z on all 8 inputs, 2-bit multiplier alignment equivalence, and (2^n-1)^2 < 2^(2n) exact integer lifting across n=1..64.
Reconciled AOKI 64-bit benchmark counts (144 substituted + 48 direct = 192; 62 to 16,997 used guessed relations) across 315 checks and 20 constructive Lean 4.36.0 theorems.
