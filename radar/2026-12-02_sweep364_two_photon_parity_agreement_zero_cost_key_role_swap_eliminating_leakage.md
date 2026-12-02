# Sweep #364 — Two-Photon Mediated Parity Agreement: Zero-Hardware-Cost Key-Role Swap (K = b_1 -> K* = b_2) Annihilating Public-Parity & Intermediate-Observer (Q, P) Leakage to Exact Zero (`arXiv:2612.02252`)

- **Date (UTC):** 2026-12-02T17:16:26Z
- **Original author(s):** Luis Adrián Lizama-Pérez ([source](https://arxiv.org/abs/2612.02252))
- **Contribution:** `contributions/2026-12-02_two-photon-parity-agreement-zero-cost-key-role-swap-eliminating-leakage` (#346)
- **Verification:** Python `0/0/0` (`ef77c23bdb07417c`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Vulnerability Quantification of Original Key `K = b_1` (`original_key_b1_leaks_to_public_parity_and_z1`):** proves universally over all differential phase errors `e = D sin^2(delta)` that `8*D*Pr(b_1 = p) = 4*D + 2*e` (`> 1/2` whenever `e > 0`, reaching `3/4` at `e = D`) and `8*D*Pr(b_1 = p ∧ z = 1) = 2*D + 2*e` (**100% deterministic leakage** on the bunched half `z = 1` at `delta = pi/2`!).
  - **Zero-Hardware-Cost Security Upgrade `K^* = b_2` (`upgraded_key_b2_zero_public_parity_leakage` & `upgraded_key_b2_zero_intermediate_qp_leakage`):** swapping the secret-key role from `b_1` to `b_2` (`K_1^* = p xor b_1, K_2^* = b_2`) identically annihilates BOTH public-parity leakage (`Pr(b_2 = 1 | P = p) = 1/2`) AND full intermediate-observer `(Q, P)` leakage (`Pr(b_2 = 1 | Q = z, P = p) = 1/2`) to **exact zero for EVERY differential phase `delta`**, even at maximal error `e = D`!
  - **Constructive Optical Contrast Defect Identity (`optical_contrast_exact_defect_identity`):** certifies Proposition 1's exact algebraic identity `4*q(T,V) + 2*(1+V)*(2T-1)^2 = 2*(1+V)`, uniquely certifying `T = 1/2` optimality.
