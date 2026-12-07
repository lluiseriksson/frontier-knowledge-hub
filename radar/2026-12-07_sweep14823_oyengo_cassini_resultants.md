# Sweep #14823 — Cassini Ovals & Resultants (`arXiv:2611.21142`, Cycle #1266)

- **Date:** 2026-12-07
- **Paper:** *Cassini ovals, translated polynomials, and the arithmetic of their discriminants and resultants*, `arXiv:2611.21142` (`math.NT`)
- **Contribution:** [#13860 — `contributions/2026-12-07_oyengo_cassini_resultants/NOTE.md`](../contributions/2026-12-07_oyengo_cassini_resultants/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14853` | **Lemma ID:** `LEM-2026-12-07-333316625`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`112/112` exact Fraction Sylvester discriminant & resultant checks, SHA-256 `20603b51...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `20603b51`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Sylvester matrix discriminants and resultants over Q (Fraction) for G_n, H_n, and Q_n across 112 parameter configurations matching Theorems A, B, C and Lemma 2.1.
Checked the Zsigmondy primitive-divisor exception at (a^2, b^2, n) = (1, -1, 6) and coprime prime-divisor realizations such as E_3(3, 2) = 151.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving the inductive Lucas identity b^2 * E_n = a^(2n) - (a^2 - b^2)^n, degree/exponent splits, and real-axis quartic Cassini identities.
