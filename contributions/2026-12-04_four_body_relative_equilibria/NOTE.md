# arXiv:2612.05960 — Strict Convexity of Spectrally Stable Circular 4-Body Relative Equilibria

- **Paper:** *Strict convexity of spectrally stable circular relative equilibria and regimes of elliptic instability in the planar four-body problem* (`arXiv:2612.05960`, `math.DS`, Xijun Hu and Li Wu)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #349
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float $\mathbb{Q}(\sqrt{3})$ + complex $4\times 4$ pencil + pocket inequalities + angular Schur complement + equilateral threshold verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Canonical Normal Form & Circular Stability Quartic (`Proposition prop:normal-form`, `Corollary cor:pockets`):**
   - Constructed the exact $4 \times 4$ complexified essential block pencil $\begin{pmatrix} (x + 2is)I - H & -S \\ -\bar S & (x - 2is)I - H \end{pmatrix}$ over exact rational complex matrices ($S = S^T$, $H = \diag((3+g)/2, 3/2)$, $x = s^2$) and proved exact determinant equality with `eq:quartic-HS`: $P_{\mathrm{ess}}(x) = P_1 P_2 - v_{11} P_2 - v_{22} P_1 - 2 v_{12}[(x-h_1)(x-h_2)+4x] + |\det S|^2$.
   - Verified `eq:c2-F` ($c_2 = \frac{31+4g+g^2-F}{2}$ with $F = \tr K^2 = 11 + \tr(R_{\mathrm{ess}}^2)$), Newton's stability bounds ($3c_1^2 \ge 8c_2$, $4c_2^2 \ge 9c_1c_3$, $3c_3^2 \ge 8c_2c_4$), and the trace window $\frac{112+28g+g^2}{4} \le F \le 31+4g+g^2 \le 43$.
   - Verified both pocket identities (`eq:pocket-identities`: $4c_2 - c_3 = 4(1-g) + 3A + (3+g)B$ and $c_3 = A + (1-g)B + \frac{4g^2}{3(3+g)} v_{12}$) and both inertial regimes ($n_-(R_{\mathrm{ess}}) = 2, c_4 > 0$ forcing $0 < g < 1$, $c_2 < \frac{12(1-g)}{10+g}$, $c_4 < \frac{4(1-g)^2}{(10+g)^2}$; and $R_{\mathrm{ess}} \succeq 0$ forcing $\tr(S^*S) \ge 4 + 2g - g^2/8$ and $\sigma_1(T)^2 \ge 1 - \frac{(2-g)^2}{16 h_1 h_2}$).

2. **Angular Schur Complement & Odd-Index Elliptic Criterion (`Proposition prop:schur`):**
   - Verified the Schur upper bound $\max_{0 \le t \le L} \frac{t(L-t)}{a+t} = 3(1-\sqrt{m_0})^2$ via the exact complete-square identity $(3r^2 + t)\cdot 3(1-r)^2 - t(3(1-r^2) - t) = (t - 3r(1-r))^2 \ge 0$ for $r = \sqrt{m_0}$.

3. **Centered Equilateral Branch & First Loss of Complete Hyperbolicity (`Section sec:equilateral`, `Proposition prop:eq-threshold`):**
   - Verified in exact $\mathbb{Q}(\sqrt{3})$ arithmetic the $4 \times 4$ determinant factorization at $i\omega$ into $Q(\omega, g) Q(-\omega, g)$ (`line 2154`), $\sigma = 3\sqrt{3} - 1 < 21/5$, $Q(1, 2) < 0$, $Q(3/4, 3) - Q_\omega(3/4, 3)^2/2 > 423/3584$, and localized Meyer–Schmidt's double root $(m_c(0) \approx 0.274423, \omega_0 \approx 0.813956) \in (3/14, (81+64\sqrt{3})/249)$ using exact rational resultant/bisection isolation.
   - Verified the concave coordinate invariants `eq:concave-R-and-m`, `eq:harmonic-u`, `eq:g-identities`, and $ab\rho \le g \le \rho$.

## Artifacts
- Zero-float Python verifier: [`verify_four_body_relative_equilibria.py`](verify_four_body_relative_equilibria.py)
- Deterministic JSON certificate: [`cert_four_body_relative_equilibria.json`](cert_four_body_relative_equilibria.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`FourBodyRelativeEquilibria.lean`](FourBodyRelativeEquilibria.lean)
