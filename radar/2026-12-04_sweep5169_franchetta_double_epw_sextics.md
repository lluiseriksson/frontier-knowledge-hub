# Sweep #5169 — GFC for Double EPW Sextics (`arXiv:2612.05309`, Cycle #358)

- **Date:** 2026-12-04
- **Paper:** *On the generalized Franchetta conjecture for double EPW sextics*, `arXiv:2612.05309` (`math.AG`)
- **Contribution:** [#5023 — `contributions/2026-12-04_franchetta_double_epw_sextics/NOTE.md`](../contributions/2026-12-04_franchetta_double_epw_sextics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5194` | **Lemma ID:** `LEM-2026-12-04-333315718`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Pieri/Giambelli Schubert, Chern-root & CK-projector verifier (SHA-256 `c2e8d6324743bdb5e65c8f85e0687e0c5696904dd23db56845f8eb642dcb09a2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact Pieri/Giambelli Schubert rings on Gr(2,5) (dim=10, deg=5) and Gr(3,6) (dim=20, deg=42): verified GM4 deg=10, Gram determinants det G_T = det G_Q = 4, and alpha_T=2/5 vs alpha_Q=3/5.
- Verified Gr(3,6) ideal I=(q_4, q_5, q_6)=0 collapses all 34 weighted degree 4..8 monomials into Q[d_1,d_2] and exact 6-root formula c_3(T^* tensor Q) = 6 d_3 + P(d_1,d_2).
- Verified P^1-bundle pushforwards pi_*(xi^4), pi_*(xi^5), all 25 orthogonal-idempotent GM4 CK projector pairs, and Cor. cor4 pushforward factor 10.
