# 2612.10928 — Non-Relativistic Limit of Ultraviolet Renormalized Semi-Relativistic Nelson Model

- **Paper:** Soichiro Sakamoto, *Non-relativistic limit of ultraviolet renormalized semi-relativistic Nelson model*, `arXiv:2612.10928`
- **Core Results Formalized & Verified:**
  1. **2D Ultraviolet Cutoff-Free Construction (`eq:Energy`, `eq:beta`)**: Explicit verification of the counterterm integrand $\frac{1}{2\omega(k)} \frac{1}{\omega(k) + |k|^2/(2m)}$ ($\omega(k) = \sqrt{|k|^2 + m_b^2}$) demonstrating convergence $E_\infty < \infty$ in $d=2$ ($\sim r \, dr / r^3$) versus logarithmic divergence in $d=3$ ($\sim r^2 \, dr / r^3$), plus semi-relativistic denominator $\beta_c(k) = (\omega(k) + \sqrt{c^2 |k|^2 + m^2 c^4} - m c^2)^{-1}$.
  2. **Relativistic Kinetic Symbol Convergence (`eq: conv rel-function`)**: Exact algebraic verification over $\mathbb{Q}$ of the dispersion difference $\frac{p^2}{2m} - \left(\sqrt{c^2 p^2 + m^2 c^4} - m c^2\right) \ge 0$ via Pythagorean rational triples ($p = \frac{2mn c t}{t^2 - 1}$) and exact upper bound $\frac{p^4}{8 m^3 c^2}$ confirming monotone convergence as $c \to \infty$.
  3. **Bosonic Fock CCR & Exponential Operator Bounds (`eq:b'dd of F`, `eq:b'dd of FF*`)**: Exact finite-mode matrix verification of creation/annihilation canonical commutation relations $[a(f), a^*(g)] = \langle f, g \rangle$, number-operator eigenvalues of $H_f$, and exponential norm weights $2\bigl(\frac{2}{t} \vee 1\bigr)\|f\|_\omega^2$.
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_nelson_nonrelativistic_feynman_kac.py` -> exact rational Pythagorean kinetic symbols, UV counterterm $d=2$ vs $d=3$ integrability exponents, and exact Fock CCR matrices (`OVERALL: ALL PASS`).
  - `lean lean/NelsonNonrelativisticFeynmanKac.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
