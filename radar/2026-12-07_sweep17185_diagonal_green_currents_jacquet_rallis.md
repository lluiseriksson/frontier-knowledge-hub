# Sweep #17185 — Diagonal Green Currents and Jacquet-Rallis Integrals (`arXiv:2612.07621`, Cycle #1403)

- **Date:** 2026-12-07
- **Paper:** *Periods of diagonal Green currents and derivatives of Jacquet--Rallis orbital integrals*, `arXiv:2612.07621` (`math.NT`)
- **Contribution:** [#16073 — `contributions/2026-12-07_diagonal_green_currents_jacquet_rallis/NOTE.md`](../contributions/2026-12-07_diagonal_green_currents_jacquet_rallis/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17215` | **Lemma ID:** `LEM-2026-12-07-333316762`
- **Verification:** **CLEAN PASS** — 22/22 exact Q(i) Cayley unitary chart, Cayley-Hamilton & exterior Clifford checks pass (SHA-256 `a9838d7d98a0e7ffd08e54149c9aac0fc1c2f96aaa11bdbadbd4928db66f7517`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified in exact Q(i) rational arithmetic that the Cayley spectral chart g_xi(M) = -xi(I-iM)(I+iM)^(-1) is strictly unitary (g^*g = gg^* = I) on Hermitian matrices (lem:spectralchart).
- Verified Cayley-Hamilton degree truncation (prop:fc) and exterior-algebra Clifford superconnection relations {iota_s, iota_s^*} = ||s||^2 I, iota_s^2 = 0 across Lambda^*(Q^n) for n=2,3,4 (prop:superconnection).
- Verified unit-ball displacement denominator positivity eq:displacement, plus 20 zero-axiom constructive Lean 4.36.0 theorems.
