# Sweep #14808 — Grube (arXiv:2611.24868): Ceresa Cycle & Hecke Shadows on X_0^+(p) (`arXiv:2611.24868`, Cycle #1251)

- **Date:** 2026-12-07
- **Paper:** *The Ceresa Cycle on X_0^+(p)*, `arXiv:2611.24868` (`math.AG`)
- **Contribution:** [#13845 — `contributions/2026-12-07_grube_ceresa_cycle_x0_plus_p/NOTE.md`](../contributions/2026-12-07_grube_ceresa_cycle_x0_plus_p/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14838` | **Lemma ID:** `LEM-2026-12-07-333316610`
- **Verification:** **CLEAN PASS** — verify_grube_ceresa_cycle_x0_plus_p.py PASS 6964/6964 + GrubeCeresaX0Plus.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `e7581fcbc6349dc03bc52a60a6c8c9c764f0e79d8eae82bc44d6f880932a8a8b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Reproduced exact class numbers h(-p), h(-4p) and X_0^+(p) genera for all primes 5 <= p < 250, independently verifying that g^+(p) < 3 occurs at p>=97 iff p in {101,103,107,131,167,191}.
Verified canonical divisor degree formulas of Proposition prop:canonicalX_0^+(p) across p == 1, 5, 7, 11 (mod 12) and exact degree-zero invariance of Sh(phi).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving shadowDeg=0 identically, Riemann-Hurwitz Fricke identity 4*gp + degF = 2*g0 + 2, mod-12 divisor divisibilities, and prime genera.
