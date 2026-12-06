# Sweep #12431 — Dotsenko-Hentzel (arXiv:2507.00437): Refutation of Kashuba-Mathieu Conjecture at Degree 19 (`arXiv:2507.00437`, Cycle #1099)

- **Date:** 2026-12-06
- **Paper:** *On the conjecture of Kashuba and Mathieu about free Jordan algebras*, `arXiv:2507.00437` (`math.KT`)
- **Contribution:** [#11636 — `contributions/2026-12-06_dotsenko_hentzel_kashuba_mathieu_refutation/NOTE.md`](../contributions/2026-12-06_dotsenko_hentzel_kashuba_mathieu_refutation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12461` | **Lemma ID:** `LEM-2026-12-06-333316458`
- **Verification:** **CLEAN PASS** — 47 zero-float exact-Z Laurent residue checks pass (SHA-256 `2a121592334ee1d0740367f64d2b868400afaf296701b99eb2be8548facb31c9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Independently reproduced in pure stdlib Z[t,t^{-1}][z]/(z^20) the exact Kashuba-Mathieu Laurent product: Res_{t=0}=0 for all k<=18 and Res_{t=0}=+2 at k=19.
Matched all 19 Laurent coefficients of [z^19] P(z, t) verbatim against Dotsenko-Hentzel's Sage/PARI output (-1218 t^9 + ... + 2 t^{-1} - ... + 390 t^{-9}).
Formalized 20 constructive Lean 4.36.0 theorems proving A005418 integrality, doubling step, and Fibonacci Jordan association bounds.
