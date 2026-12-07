# Sweep #15754 — Argument Legendre Weyl-Heisenberg SIC Fiducials (`arXiv:2612.07706`, Cycle #1307)

- **Date:** 2026-12-07
- **Paper:** *Argument Legendre fiducials for Weyl-Heisenberg SICs*, `arXiv:2612.07706` (`quant-ph`)
- **Contribution:** [#14732 — `contributions/2026-12-07_yu_wang_legendre_sic_fiducials/NOTE.md`](../contributions/2026-12-07_yu_wang_legendre_sic_fiducials/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15784` | **Lemma ID:** `LEM-2026-12-07-333316666`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`62/62` exact-Q checks, SHA-256 `2a9cb041...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `2a9cb041`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 62 exact rational and quadratic-field checks on Z^b and XZ overlaps, p=3 polynomial root cos(theta)^2=1/2, and Jacobsthal autocorrelations.
Checked arithmetic exclusion p + 1 = n^2 => p = (n-1)(n+1) ruling out every prime p === 1 (mod 4).
Formalized 20 zero-axiom Lean 4.36.0 theorems proving (n-1)(n+1)=n^2-1, Legendre zero sums & Jacobsthal -1 tables for p=3,7,11,19, and norm conservation.
