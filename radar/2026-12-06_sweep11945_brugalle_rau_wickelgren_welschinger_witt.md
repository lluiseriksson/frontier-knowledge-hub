# Sweep #11945 — Welschinger-Witt Invariants and Quadratic Gromov-Witten Theory on del Pezzo Surfaces (`arXiv:2509.04172`, Cycle #1058)

- **Date:** 2026-12-06
- **Paper:** *Welschinger--Witt invariants*, `arXiv:2509.04172` (`Real & Enriched Algebraic Geometry, A^1-Homotopy Theory & Enumerative Geometry`)
- **Contribution:** [#11214 — `contributions/2026-12-06_brugalle_rau_wickelgren_welschinger_witt/NOTE.md`](../contributions/2026-12-06_brugalle_rau_wickelgren_welschinger_witt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11975` | **Lemma ID:** `LEM-2026-12-06-333316417`
- **Verification:** **CLEAN PASS** — 188 zero-float exact-Q/Z checks pass (SHA-256 `3178d2713a6ed910644582129b3b337053152c80b82d1aebe160b8be888a3db4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Beta-Integral Difference Triangle (Intro & Thm. thm:intro:P2): transforms real Welschinger curve counts into Serre Witt invariants unramified away from {2,3}, proving equality on P^2 over all non-2,3 fields.
- Rational del Pezzo Proof deg >= 6 (Thm. thm:dP6): reduces via quadratic Abramovich-Bertram and tropical floor diagrams to prove V_d = Q_{X,D} for all rational del Pezzo surfaces of degree >= 6.
