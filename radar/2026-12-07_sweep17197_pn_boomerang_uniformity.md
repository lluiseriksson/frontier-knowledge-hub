# Sweep #17197 — PN Boomerang Uniformity (`arXiv:2612.06378`, Cycle #1415)

- **Date:** 2026-12-07
- **Paper:** *Polynomials with Low Boomerang Uniformity from PN Functions*, `arXiv:2612.06378` (`math.NT, cs.IT, math.IT`)
- **Contribution:** [#16085 — `contributions/2026-12-07_pn_boomerang_uniformity/NOTE.md`](../contributions/2026-12-07_pn_boomerang_uniformity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17227` | **Lemma ID:** `LEM-2026-12-07-333316774`
- **Verification:** **CLEAN PASS** — verify_pn_boomerang_uniformity.py verified #S_00(1)=#S_11(1)=(q-3)/4, beta_F <= 2, delta_F(a, b!=0) <= 2, and delta_F(a,0)=(q+1)/4 across q=7,11,19 (SHA-256 `0b56cb0cd3c67b8e8f780eae306781ad1553101b0e48753abd18c9e871c9572e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized `sqMod_even_sub`, character periodicity `chi7_period`, and exact GF(7) differential & boomerang uniformity upper bounds (`duCount7 <= 2`, `buCount7 <= 2`) in zero-axiom Lean 4.36.0.
- Verified exhaustive finite-field tables for `F(x) = x^2(1 + chi(x))` over GF(7), GF(11), and GF(19) with zero floats.
- Confirmed exact locally-APN behavior `delta_F(a, 0) = (q + 1)/4` and non-zero difference cap `<= 2` (`DU_theorem`, `BU_theorem`).
