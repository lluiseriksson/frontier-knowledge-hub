# The Price of Exact Shapley Values: Exact Rao Parity-Gap Identities, Balanced End-Layer Excess, Cubic Hermite Proof & Order-5 Nullspace Witness

- **Original Paper:** Gonzalo Uribarri & Antonis Matakos, [arXiv:2612.00325](https://arxiv.org/abs/2612.00325)
- **Date (UTC):** 2026-12-02T21:49:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`abb9b0a83a69510b`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_exact_shapley_rao_hermite.py`](src/verify_exact_shapley_rao_hermite.py), [`lean/ExactShapleyRaoHermite.lean`](lean/ExactShapleyRaoHermite.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gonzalo Uribarri and Antonis Matakos ([arXiv:2612.00325](https://arxiv.org/abs/2612.00325), *The Price of Exact Shapley Values: Lower Bounds by Interaction Order, Deterministic Rules, and ArraySHAP*) prove Theorem `thm:cost` (Rao lower bound `R(n,t)` for exact Shapley values of order `<= t`, with `R(n,2)=2n`, `R(n,3)=C(n,2)+n+1`, `R(n,4)=n^2-n+2`, `R(14,4)=184`) and Theorem `thm:endlayer` (Hermite end-layer rule `H(a,b)` exactness on `D(a,b)`, balanced excess `|D(a,b)| - R(n,t)`, and failure at order `a+b+1`).

## Our Verified Contribution

1. **Exact Rao Two-Term Gap Identities & Closed Forms (Lean 4):** Proves constructively for ALL `n, m : Nat` the exact identities `S(n+1, m) + C(n, m) = 2*S(n, m)` (even `t = 2m`) and `S(n+1, m+1) = 2*S(n, m) + C(n, m+1)` (odd `t = 2m+1`), establishing Theorem `thm:cost`(b) parity dominance with exact gap `C(n-1, ceil(t/2))`, plus universal closed forms for `t = 2, 3, 4` and exact balanced end-layer excess `|D(m,m)| - R(n,2m) = 2*S(n-1,m-1)` and `|D(m+1,m)| - R(n,2m+1) = S(n,m)` (`thm:endlayer`(ii)).
2. **Exact Cubic Hermite Quadrature & Zero-Axiom Benchmark Cert (Lean 4):** Proves the cleared-denominator cubic Hermite quadrature identity `12*c0 + 6*c1 + 4*c2 + 3*c3 = 6*(p(0)+p(1)) + (p'(0)-p'(1))` for all `c0, c1, c2, c3 : Int`, and certifies `R(14,4) = 184`, `|D(2,2)| = 212` (excess `28`), and `R(6, 2..4)` with zero axioms.
3. **Full Basis Recovery & Explicit Order-5 Sharpness Witness (Python `0/0/0`):** Audits `190` `(n,t)` pairs (`2 <= t <= n <= 20`), verifies exact `H(2,2)` Shapley recovery across ALL `57` order-`<=4` unanimity basis games for `n = 6` (reading only the `44` sets of `D(2,2)`), and constructs an explicit order-5 witness `h_5(S) = (+1 if 0 in S else -1) * [|S| == 3]` vanishing on ALL `44` coalitions of `D(2,2)` with zero order-6 Möbius dividend yet exact `phi_0(h_5) = 1/3 != 0` (`thm:endlayer`(iii)).
