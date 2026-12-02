# Sweep #397 — Absolute Concentration Robustness Under Weak Reverse Reactions: Constructive Lean 4 Proofs of Minimal ACR Monotonicity, Rational-Exponent Realization & EnvZ-OmpR Limit (`arXiv:2612.01996`)

- **Date (UTC):** 2026-12-02T19:13:44Z
- **Original author(s):** Sibo Peng, Chen Deng & Yuntao Zou ([arXiv:2612.01996](https://arxiv.org/abs/2612.01996))
- **Contribution:** `contributions/2026-12-02_acr-weak-reverse-reactions-monotonicity-rational-exponents-and-envz-lean` (#379)
- **Verification:** Python `0/0/0` (`7f8e82ff891e4bc9`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Proofs (`4/4` theorems, `0 Classical.choice`, `1` axiom-free):** proves strict monotonicity of `a(b)` for ALL positive rate constants (`thm:minimal`), exact residual identity `b_+ - delta*k_1/(eps*mu_2) = mu_1*a_+/(mu_2*b_+)`, exact steady-state deviation & ray conservation for the `(k, m)` rational-exponent family (`thm:realize`), and zero-axiom EnvZ-OmpR limit `189/12140` at `delta = 1/10` (`thm:envz`).
  - **Exact Pure-`Q` Mass-Action Flux Audit:** verifies `24` minimal-ACR configs, `32` rational-exponent `(k, m) in {1..4}^2` configs, and all `8`-species EnvZ-OmpR steady-state balances `r_3 = r_4 = r_5 = r_6 = J` with `a* = 3/4` identically in `Q`.
