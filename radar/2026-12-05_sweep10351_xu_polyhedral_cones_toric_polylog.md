# Sweep #10351 — GL_n(Q)-Equivariant Spherical Chains, Conical Duality and Trace-Fixed Milnor K-Theory of G_m^n (`arXiv:2607.01543`, Cycle #799)

- **Date:** 2026-12-05
- **Paper:** *A note on polyhedral cones and toric polylogarithms*, `arXiv:2607.01543` (`Milnor K-Theory, Polyhedral Cone Algebras & Steinberg Modules`)
- **Contribution:** [#9889 — `contributions/2026-12-05_xu_polyhedral_cones_toric_polylog/NOTE.md`](../contributions/2026-12-05_xu_polyhedral_cones_toric_polylog/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10381` | **Lemma ID:** `LEM-2026-12-05-333316158`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_xu_polyhedral_cones_toric_polylog.py`, `-W error`, 203 exact d^2=0-stellar/cone-duality/wedge-filtration checks, sha256 `80389fb0aa147a7f9ef1ed11791a940b4e57458ec4cae5a920036e79f268c04d`) + Lean 4.36.0 (`XuPolyhedralConesToricPolylog.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `80389fb0aa147a7f9ef1ed11791a940b4e57458ec4cae5a920036e79f268c04d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cone-algebra duality filtrations: proves D exchanges pointwise dimension F_p (product min) and wedge convolution F^D_p (sum), recovering St_n(Q) in top graded quotient.
- Trace-fixed Gersten morphism: lifts spherical chains C(n)[1] of S^{n-1} GL_n(Q)-equivariantly into integral trace-fixed K_*(G_m^n)^{(0)} via tame symbols.
- Rank-2 stellar sufficiency: shows barycentric completion reduces all spherical subdivision relations to quadratic rank-2 relations for toric polylogarithms.
