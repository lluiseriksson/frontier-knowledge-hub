# Sweep #15300 — Finite Length for GL_2(F) Mod-p Representations (`arXiv:2611.20896`, Cycle #1298)

- **Date:** 2026-12-07
- **Paper:** *A note on finite length for GL_2*, `arXiv:2611.20896` (`math.NT`)
- **Contribution:** [#14302 — `contributions/2026-12-07_dotto_le_lehung_gl2_finite_length/NOTE.md`](../contributions/2026-12-07_dotto_le_lehung_gl2_finite_length/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15330` | **Lemma ID:** `LEM-2026-12-07-333316657`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`136/136` exact-Q checks, SHA-256 `7e1a46d0...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `7e1a46d0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 136 exact integer/rational checks on 5x5 block-upper-triangular Casimir nilpotency extensions mod p, unipotent scaling t^-n u(a) t^n, and SL_2(F_p) generation.
Confirmed odd-prime Maschke coprimality gcd(4, p) = 1 for p > 2 vs characteristic-2 breakdown.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving Weyl-unipotent conjugation, torus scaling, Serre index bounds, and mod-p Casimir nilpotency witnesses.
