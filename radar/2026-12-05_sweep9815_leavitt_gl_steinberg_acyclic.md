# Sweep #9815 — Integral Acyclicity & Unstable Steinberg Isomorphism over L_{F_2}(1,2) (`arXiv:2609.08428`, Cycle #708)

- **Date:** 2026-12-05
- **Paper:** *General linear and Steinberg groups over the Leavitt algebra L_{F_2}(1,2)*, `arXiv:2609.08428` (`Algebraic K-Theory, Leavitt Algebras & Unstable Group Homology`)
- **Contribution:** [#9431 — `contributions/2026-12-05_leavitt_gl_steinberg_acyclic/NOTE.md`](../contributions/2026-12-05_leavitt_gl_steinberg_acyclic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9845` | **Lemma ID:** `LEM-2026-12-05-333316067`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_leavitt_gl_steinberg_acyclic.py`, `-W error`, 30 exact leaf-orthogonality/Kraft/presentation-bound checks, sha256 `13a65aea8e853d6dac4794ea47218a2dc77a41dbc5f3699c3394f8aed6bc5933`) + Lean 4.36.0 (`LeavittGlSteinbergAcyclic.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `13a65aea8e853d6dac4794ea47218a2dc77a41dbc5f3699c3394f8aed6bc5933`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Integral acyclicity at every fixed rank (`Proposition prop:zero-padding` + frame complex): proves `H_n(GL_r(R), Z) = 0` for all `n > 0` and `r >= 1` via stabilization endomorphism `c(u) = e u e^* + f f^*` (`c_*` locally nilpotent & idempotent) and simultaneous frame extension (`Proposition prop:frame-cone`).
- Unstable Steinberg isomorphism (`Section sec:steinberg`): simple connectivity of the rank-4 frame complex + Brown's presentation + Voronetsky refinement yields `St_r(R) ~= GL_r(R)` for every `r >= 3`.
- Explicit finite presentation of `R^x` (`Proposition prop:explicit-presentation`): rank-5 Krstic-McCool criterion (`m = 194 > 3*4^3 + 1 = 193`) constructs an explicit presentation with `20(4^{195}-1)/3` generators and `120` explicit Leavitt relations.
