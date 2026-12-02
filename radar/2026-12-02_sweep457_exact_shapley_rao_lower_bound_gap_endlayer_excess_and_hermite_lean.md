# Sweep #457 — The Price of Exact Shapley Values: Exact Rao Parity-Gap Identities, Balanced End-Layer Excess, Cubic Hermite Proof & Order-5 Nullspace Witness (`arXiv:2612.00325`)

- **Date (UTC):** 2026-12-02T21:49:28Z
- **Original author(s):** Gonzalo Uribarri & Antonis Matakos ([arXiv:2612.00325](https://arxiv.org/abs/2612.00325))
- **Contribution:** `contributions/2026-12-02_exact-shapley-rao-lower-bound-gap-endlayer-excess-and-hermite-lean` (#440)
- **Verification:** Python `0/0/0` (`abb9b0a83a69510b`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Rao Gap, End-Layer Excess & Cubic Hermite Proofs (Lean 4 `6/6`, `0 Classical.choice`, `1` axiom-free):** proves the exact Pascal prefix-sum gaps `C(n-1, ceil(t/2))` for all even and odd `t` (`thm:cost`(b)), universal `t = 2, 3, 4` closed forms, exact balanced end-layer excess (`thm:endlayer`(ii)), cubic Hermite quadrature over `Int` for `H(2,2)`, and a zero-axiom cert for `R(14,4) = 184` & `|D(2,2)| = 212`.
  - **57-Basis Exact `H(2,2)` Recovery & Explicit Order-5 Sharpness Witness (`0/0/0`):** audits `190` `(n,t)` pairs, recovers exact Shapley values for all `57` order-`<=4` basis games (`n = 6`), and builds an explicit order-5 game vanishing on all `44` coalitions of `D(2,2)` with `phi_0 = 1/3 != 0`.
