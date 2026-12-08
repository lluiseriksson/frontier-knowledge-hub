# Sweep #19789 — Existential Definability in F_p(t) (`arXiv:2612.11560`, Cycle #1782)

- **Date:** 2026-12-08
- **Paper:** *Existential Definability in F_p(t)*, `arXiv:2612.11560` (`Mathematical Logic & Arithmetic Geometry (math.LO, math.NT)`)
- **Contribution:** [#18293 — `contributions/2026-12-08_existential_definability_fpt/NOTE.md`](../contributions/2026-12-08_existential_definability_fpt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19819` | **Verifier SHA-256:** `dc33fdb0cc93c26d8b6e05b576f1b472195ab9a0bc8967453437118d2dc95949`
- **Verification:** **CLEAN PASS** — `python -W error verify_existential_definability_fpt.py` -> `CHECKS=101`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ExistentialDefinabilityFpt.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified characteristic-p Frobenius linearization (1+t)^{p^d} = 1 + t^{p^d}, ultrametric depth laws, Q = p^s >= 25 pole identities, and Riemann-Hurwitz unramified lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for Riemann-Hurwitz identity ySize*d - 2*(2d-2) = (ySize-4)*d + 4, height power scaling, and Q >= 25 prime-power bounds (ALL_ZERO_BAD)
