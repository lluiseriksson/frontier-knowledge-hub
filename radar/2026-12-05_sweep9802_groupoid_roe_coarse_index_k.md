# Sweep #9802 — Groupoid-Equivariant Roe Algebras, KC_*(-; G, A) & Universal Modules (`arXiv:2609.37679`, Cycle #695)

- **Date:** 2026-12-05
- **Paper:** *Roe algebras and coarse index maps for spaces with proper actions of etale groupoids. I*, `arXiv:2609.37679` (`Operator Algebras & Noncommutative Geometry / Coarse Index Theory`)
- **Contribution:** [#9418 — `contributions/2026-12-05_groupoid_roe_coarse_index_k/NOTE.md`](../contributions/2026-12-05_groupoid_roe_coarse_index_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9832` | **Lemma ID:** `LEM-2026-12-05-333316054`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_groupoid_roe_coarse_index_k.py`, `-W error`, 151 exact Ad_V/projection/balanced-product/trace checks, sha256 `a5ba876a80edd5a63c5c6b6fa9494fb43b0fbe84893d3e7e0470cb3fea67ddf2`) + Lean 4.36.0 (`GroupoidRoeCoarseIndexK.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a5ba876a80edd5a63c5c6b6fa9494fb43b0fbe84893d3e7e0470cb3fea67ddf2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Adjointability & non-adjointable `Ad_V` (`Thms 1.1 & 1.2`): proves properly supported locally compact operators are adjointable, so even non-adjointable properly supported isometries `V` define `Ad_V(T) = (V o (V o T)^*)^*` satisfying `Ad_W o Ad_V = Ad_{W o V}` with `V`-independent `K`-theory.
Equivariant coarse `K`-theory functor (`Thm 1.3`): constructs `KC_*(Z; G, A) = varinjlim K_*(C^*_G(E, pi))`, invariant under coarsely close proper equivariant maps.
Universal simplicial & Rips modules (`Thms 1.4 & universal module`): constructs universal `|Delta|, G, A`-modules via equivariant balanced-product covers (`151` symbolic checks verified).
