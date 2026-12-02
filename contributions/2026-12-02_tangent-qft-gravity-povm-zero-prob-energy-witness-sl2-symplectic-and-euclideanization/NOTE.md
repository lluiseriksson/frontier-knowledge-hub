# Tangent-Bundle QFT-Gravity Coupling: Exact POVM Energy-Share Conservation & Zero-Probability Witness, Symplectic Uncertainty Invariance, and Observer-Frame Euclideanization

## Original Author Attribution & Provenance

- **Source paper:** Vasilios Zarikas, *"Integrating Quantum Fields and Gravitation"*, [arXiv:2611.36320](https://arxiv.org/abs/2611.36320) (2026).
- **Original author's core contributions (strictly credited to Vasilios Zarikas):**
  - Tangent-bundle Minkowski-fiber QFT coupled to classical gravity via generalized Lüders spatial localization POVMs (eq. 594), positive assigned energy shares $\mathcal{E}_A = \mathrm{Tr}(\widehat H_R^{1/2}\rho \widehat H_R^{1/2} E_A)$ vs. conditional mean energies (Section 4.2), Gaussian wave-packet spreading (eq. 723), Robertson–Schrödinger covariance evolution (eqs. 740–745), and observer-frame Euclideanized metric distortion $D_{x,u}(X)$ via $q_x(U, V) = \eta_x(U, V) + 2\eta_x(u, U)\eta_x(u, V)$ (eq. 914).

## Our Formally Verified Exact Operator-Algebraic & Geometric Theorems (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Exact POVM Energy-Share Conservation & Zero-Probability Positive-Energy Witness (`povm_zero_prob_nonzero_energy_witness`):**
   Constructed an explicit $2\times 2$ rational witness ($S = H^{1/2} = \begin{pmatrix}2&1\\1&2\end{pmatrix}$, $\rho = |1\rangle\langle 1|$, $E_1 = |0\rangle\langle 0|$, $E_2 = |1\rangle\langle 1|$) proving axiom-free in Lean that $p_1 = \mathrm{Tr}(\rho E_1) = 0$ **yet** $\mathcal{E}_1 = \mathrm{Tr}(S\rho S E_1) = 1 > 0$, while $\mathcal{E}_1 + \mathcal{E}_2 = 1 + 4 = 5 = \mathrm{Tr}(\rho H)$, formally certifying Section 4.2 alongside the $E_1 = E_2 = I/2$ double-counting obstruction.
2. **Exact Wave-Packet Spreading AM–GM Minimum-Width Bound (`wavepacket_spreading_amgm_bound`):**
   Proved $\sigma_M^2(t) - \frac{|t-t_1|}{m_R} = \frac{(2 m_R \sigma_0^2 - |t-t_1|)^2}{4 m_R^2 \sigma_0^2} \ge 0$ for all $(m_R, \Delta t, \sigma_0)$.
3. **Universal $\mathrm{SL}(2)$ Symplectic Invariance of Robertson–Schrödinger Uncertainty (`symplectic_sl2_invariance_universal`):**
   Proved for every $2\times 2$ matrix $M$ with $\det M = 1$ and every symmetric covariance $C$ that $M\Omega M^T = \Omega$ and $\det(M C M^T) = \det(C)$ identically.
4. **Universal Observer-Frame Euclideanization $q_x(V, V) > 0$ (`observer_frame_euclideanization_positive`):**
   Proved for every nonzero 4-vector $V = (v_0, v_1, v_2, v_3)$ (including every nonzero null vector $\eta(V,V) = 0$) that $q_x(V,V) = \eta(V,V) + 2\eta(u,V)^2 = v_0^2 + v_1^2 + v_2^2 + v_3^2 > 0$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_tangent_qft_gravity_sharp.py`](src/verify_tangent_qft_gravity_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: ebb3c425008c7a8f`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/TangentQFTGravitySharp.lean`](lean/TangentQFTGravitySharp.lean) — 4 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
