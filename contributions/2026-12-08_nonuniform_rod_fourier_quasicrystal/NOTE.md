# arXiv:2612.06819 — Non-Uniform Rods and a Family of Fourier Quasicrystals with a Common Spectrum

- **Author:** Gregory Berkolaiko
- **arXiv:** `2612.06819`
- **Contribution ID:** `2026-12-08_nonuniform_rod_fourier_quasicrystal`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Vertex scattering transmission/reflection algebra (`eq:r_t`, `eq:sigma_j`): $r_j = (w_j - w_{j+1})/(w_j + w_{j+1})$, $t_j^2 = 4 w_j w_{j+1}/(w_j + w_{j+1})^2$, obeying exact unitarity $r_j^2 + t_j^2 = 1$, $\det(\sigma_j) = -1$, and $\sigma_j^2 = I_2$.
2. Exact multilinear secular Lee–Yang polynomial (`eq:F_explicit`): $F(\zeta_1, \dots, \zeta_N) = \sum_{A \subseteq [N]} \prod_{[a,b]\text{ runs}}(r_{a-1} r_b) \prod_{j\in A} \zeta_j$ matching $\det(I - Z S)$ across concrete rational bond lengths & step weights for $N = 2, 3, 4$ ($r_0 = 1, r_N = -1$).
3. Exact run-decomposition sum over cuts vs transmissions (`lem:secular_poly` proof): summing $(r_j^2 + t_j^2)$ over sub-run boundaries leaves $r_{a-1} r_b$ invariant, guaranteeing non-vanishing of all $2^N$ monomials when $r_j \ne 0$.
4. Self-reciprocity symmetry `eq:self_reciprocal` and weight-independent Fourier quasicrystal spectrum $\widehat{\mathcal L}_\ell$ (`eq:spectrumK`).
