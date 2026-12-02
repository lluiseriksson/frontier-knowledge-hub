# Sweep #450 — Matrices Detecting WLP for 3-Variable Monomial ACIs: Complete Lean 4 Proof of obs:helpful-identities(b), Zero-Axiom Nonvanishing & Exact Pure-Q Audit of det(A^{(eps)}(-K)) (`arXiv:2612.00554`)

- **Date (UTC):** 2026-12-02T21:49:27Z
- **Original author(s):** Matthew Davidson Booth & Adela Vraciu ([arXiv:2612.00554](https://arxiv.org/abs/2612.00554))
- **Contribution:** `contributions/2026-12-02_wlp-three-var-monomial-aci-matrix-obs-identities-and-det-minus-k-lean` (#433)
- **Verification:** Python `0/0/0` (`9b3e582041351ada`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Complete Constructive Lean 4 Proofs (`4/4`, `0 Classical.choice`, `2` axiom-free):** proves the `(K, L, a_3)` parameter bijection (`eq:range-of-L`), **Observation `helpful-identities`(b)** (`sum (-1)^q C(alpha,q) C(x-q, beta) = C(x-alpha, beta-alpha)`) for all `alpha, beta : Nat` and `x : Int`, ZERO-AXIOM unconditional nonvanishing of **Theorem `detA-not-identically-zero`**, and a ZERO-AXIOM kernel cert for `4x4` `det(A^{(eps)}(-1)) = +/-1` and the `14x14` Example `(4, 7, 2)` (`det = -4`).
  - **Exact Pure-`Q` Matrix Determinant Audit:** verifies **Theorem `detA-not-identically-zero`** (sign & rational value) across `24` `(K, L, a_3, eps)` matrices up to `14x14`, `921` checks of `obs:helpful-identities`(a,b), and `22` WLP nonvanishing evaluations at `t >= L` (`0/0/0`).
