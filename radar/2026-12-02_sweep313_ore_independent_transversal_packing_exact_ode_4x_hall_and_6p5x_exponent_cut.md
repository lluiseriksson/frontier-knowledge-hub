# Sweep #313 — Ore-Type Independent Transversal Packing: Exact ODE & Asymmetric Weight Tightness, 4x Hall Density, 112x-133x Completion Cut, 6.5x Error-Exponent Cut (52->8) & 3.58x Halving Tail Boost (`arXiv:2612.00775`)

- **Date (UTC):** 2026-12-02T12:58:33Z
- **Original author(s):** Xin Zhang ([arXiv:2612.00775](https://arxiv.org/abs/2612.00775))
- **Contribution:** `contributions/2026-12-02_ore-independent-transversal-packing-exact-ode-4x-hall-density-and-6p5x-error-exponent-cut` (#294)
- **Verification:** Python `0/0/0` (`52f09cf462eaa704`), Lean 4.36.0 `7/7` (`0 Classical.choice`, `3` axiom-free)
- **Key verified results:**
  - **Exact Discrete ODE & Asymmetric-Edge Tightness:** formalized $B_{i+1}-B_i = a p s_i B_i B_{i+1} \ge a p s_i B_i^2$, AM–GM pair-weight induction, and proved $z_f^+ \le 4/\varepsilon - 1$ while certifying an asymmetric edge witness showing the factor $2$ in $2 B_{i+1}$ cannot be dropped in general.
  - **`4x` Hall-Density Sharpening & `112x-133x` Terminal Completion Cut:** upgrades $\eta = \varepsilon^2/128$ to $(1-o(1))\varepsilon^2/32$ (`39501/80000 > 3.95/8` at $E_J=1/100$) and slashes $K_0 = 200/\eta$ to $7/\eta_{\mathrm{sharp}}$ (`> 112.8x` concrete, `400/3 = 133.3x` asymptotic).
  - **`6.5x` Nibble Error-Exponent Cut (`52 -> 8`) & `2.72x-3.58x` Halving Tail Boost:** tightens Lemma 3.4/3.3/3.2 constants (`12 -> 6.5`, `13 -> 7`, `52 -> 8`) and certifies via exact 32nd-power Nat inequalities (zero axioms!) a `> 2.72x` (`S>=50`) / `> 2.88x` (`S->inf`) / `> 3.58x` (with denominator tightening) halving tail boost in Lemma 5.1.
