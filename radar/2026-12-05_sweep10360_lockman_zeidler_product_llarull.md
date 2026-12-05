# Sweep #10360 — Arbitrary-Parity Product Llarull and Geroch Rigidity via Clifford-Linear T^m Spectral Flow (`arXiv:2606.15710`, Cycle #808)

- **Date:** 2026-12-05
- **Paper:** *Scalar curvature rigidity for products of convex hypersurfaces*, `arXiv:2606.15710` (`Differential Geometry, Dirac Index Theory & Scalar Curvature Rigidity`)
- **Contribution:** [#9898 — `contributions/2026-12-05_lockman_zeidler_product_llarull/NOTE.md`](../contributions/2026-12-05_lockman_zeidler_product_llarull/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10390` | **Lemma ID:** `LEM-2026-12-05-333316167`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_lockman_zeidler_product_llarull.py`, `-W error`, 48 exact product-scalar-curvature/Euler-parity/n>=3 checks, sha256 `eb80c04d49313fe4d4426d79aa8d6897d0b91eb38f6853ce605a6f9eaa40d8da`) + Lean 4.36.0 (`LockmanZeidlerProductLlarull.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `eb80c04d49313fe4d4426d79aa8d6897d0b91eb38f6853ce605a6f9eaa40d8da`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Mixed & odd product Llarull theorem: removes even-dimensionality requirements by solving the vanishing classical Dirac index problem on e.g. S^3 x S^3.
- Clifford-linear T^m family index: pairs Clifford-module bundle families over T^m realizing the Bott class in K^m(T^m).
- Optimal splitting with circle factors: proves M ~= N x F for n >= 3, area-preserving diffeomorphism for n = 2, and flat torus rigidity for n = 0.
