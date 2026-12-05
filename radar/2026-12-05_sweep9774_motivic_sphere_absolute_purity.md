# Sweep #9774 — Absolute Purity of the Motivic Sphere Spectrum After Inverting Characteristics (`arXiv:2611.41079`, Cycle #667)

- **Date:** 2026-12-05
- **Paper:** *Motivic absolute purity after inverting the characteristics*, `arXiv:2611.41079` (`Motivic Homotopy Theory & Arithmetic Geometry`)
- **Contribution:** [#9390 — `contributions/2026-12-05_motivic_sphere_absolute_purity/NOTE.md`](../contributions/2026-12-05_motivic_sphere_absolute_purity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9804` | **Lemma ID:** `LEM-2026-12-05-333316026`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_motivic_sphere_absolute_purity.py`, `-W error`, 865 exact Nisnevich/cdh/torus/Bott checks, sha256 `2ba4c334fa3e48cda07b83b17ae258ac4ceec03bf0faff420b42f41d22ce53cb`) + Lean 4.36.0 (`MotivicSphereAbsolutePurity.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `2ba4c334fa3e48cda07b83b17ae258ac4ceec03bf0faff420b42f41d22ce53cb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Settles Deglise's Conjecture B away from residue characteristics (`thm:pur1`): `1_X[char(X)]^{-1}` is `i`-pure for any closed immersion between regular noetherian schemes without assuming `2` is inverted when `2 not in char(X)`.
Eta-cofiber reduction via `MGL` & Temkin `p`-alterations (`Cor. MGLpur`, `Lemma Gabber362`): Mantovani's cobar resolution reduces `(1/eta)[p^{-1}]` to `MGL[p^{-1}]`, proved via log-smooth alterations and a `(G_m)^{r-1}` torus action on semistable charts without etale localization.
Two-local `eta`-inverted sphere via Witt cdh vanishing (`Prop. 1eta2pur`, `Lemma Ijfin`): for odd prime `p`, `D = Z_{(p)}[u]/(u^2 + p - 1)` forms a Nisnevich neighborhood of `p` with imaginary quadratic `Frac(D)` (no real orderings), bounding `cd_2(kappa(x)) <= dim(V) + 2` so `RGamma_cdh(V, I_cdh^m) = 0` for `m > dim(V) + 2`.
Integral `MGL`/`HZ` bridge (`Lemma purMGLHZ`): invokes Bachmann-Hopkins' integral Hopkins-Morel isomorphism to prove `MGL` purity over Dedekind domains directly from `HZ` purity.
