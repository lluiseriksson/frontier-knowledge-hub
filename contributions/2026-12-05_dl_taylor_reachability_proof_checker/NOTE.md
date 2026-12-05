# arXiv:2611.25303 — Proof Checking Continuous Reachability ($\mathsf{d}\mathcal{L}$ & Lean 4 ARCH-COMP)

- **Paper**: *Proof Checking Continuous Reachability* (Long Qian & André Platzer, CMU & KIT, 2026).
- **Main Results**:
  1. **Completeness of $\mathsf{d}\mathcal{L}$ for Taylor Model Enclosures (`Theorem 3`–`Theorem 7`)**: Proves that for every polynomial ODE reachability problem $\mathcal{R} = (\mathcal{X}, p, T)$, any $\epsilon$-contractive Picard-valid Taylor model trace $\models_{\mathbb{P}} \phi_{\mathcal{R}} \in (\mathcal{T}_0, \dots, \mathcal{T}_N)$ (including preconditioned compositions $\mathcal{U}_i \circ \mathcal{V}_i$) is deductively provable in differential dynamic logic ($\vdash_{\mathsf{d}\mathcal{L}}$) using only differential invariants (`dI`), differential cuts (`dC`), topological enclosure (`Enc`), and step extension (`StepExt`).
  2. **Lean 4 & KeYmaera X Proof Checkers (`Sec. 4`, `Table 1`)**: Implements a reflective Lean 4 checker over deep-embedded $\mathsf{d}\mathcal{L}$ capable of certifying 8/8 valid Ariadne ARCH-COMP traces (e.g. Robertson 3 with 134,888 steps) AND exposes concrete soundness bugs in **Flow\*** and **JuliaReach** where 9/9 extracted certificates fail Picard validity.
  3. **Exact Rational Unsoundness Witnesses (`Sec. B`)**:
     - On $x' = x^2$ ($x(t) = x_0 / (1 - x_0 t)$):
       - **Flow\*** (`x_0 = 9/8`, `t_* = 1/1024 - 1/2^30`): exact flow $x(t_*) = \frac{9663676416}{8580497417}$ exceeds Flow\*'s enclosure upper bound $\frac{1268030346289239}{1125899906842624}$ by $\frac{1265519231797959921}{9660781242463675857502208} > 0$, and violates its claimed `SAFE` bound $\frac{9447563}{8388608}$ by $\frac{3374224157}{71978429276225536} > 0$.
       - **JuliaReach** (`x(0) = 1`, `T = 1/8`): exact flow $x(1/8) = \frac{8}{7}$ exceeds JuliaReach's enclosure upper bound $\frac{643370373474267}{562949953421312}$ by $\frac{7013050627}{3940649673949184} > 0$.
