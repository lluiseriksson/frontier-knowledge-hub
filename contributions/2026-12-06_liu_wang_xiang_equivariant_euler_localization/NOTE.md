# Equivariant Localization of $K$-Homological Euler Class (`arXiv:2507.21415`, Cycle #1074)

- **Paper:** *Equivariant Localization of $K$-Homological Euler Class for Almost Connected Lie Groups*, Hongzhi Liu, Hang Wang, Zijing Wang, and Shaocong Xiang (`arXiv:2507.21415`).
- **Core Results:**
  1. **Vertically Representable Localization Algebra ($RVC_L^*(E_i)^G$):** Extends Witten deformation $\frac{D}{t} + A$ ($t \in [1,\infty)$) from discrete groups to proper cocompact $G$-spin manifolds with $G$ almost connected, where Morse–Bott zeros decompose into orbits $Z = \bigsqcup_{i=1}^k G/H_i$ with normal bundles $E_i$.
  2. **Equivariant Poincaré Duality (Thm. PD):** Proves $K_G^0(E) \cong K_0(RVC_L^*(E)^G)$ without cutting-and-pasting, yielding $T : \bigoplus_{i=1}^k K_{H_i}^0(V_i) \to K_0(C_L^*(X)^G)$.
  3. **Explicit Twisted Spinor Formula (Thm. 1(3)):** When $Z_i$ is $G$-orientable, $\kappa_i = 0$ if $\dim V_i$ is odd and $\kappa_i = \deg(A|_{Z_i})([s_i^+] - [s_i^-]) \in R^{\tau_i}(H_i)$ if $\dim V_i$ is even.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_liu_wang_xiang_equivariant_euler_localization.py`) + 20-theorem constructive Lean 4.36.0 proof (`LiuWangXiangEquivariantEulerLocalization.lean`, `0 Classical.choice`, `0 sorry`).
