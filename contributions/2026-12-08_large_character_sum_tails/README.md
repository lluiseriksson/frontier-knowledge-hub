# 2612.11338 — Distribution of Large Character Sums

- **Paper:** Zikang Dong, Weijia Wang, Hao Zhang, and Shengbo Zhao, *Distribution of large character sums*, `arXiv:2612.11338`
- **Core Results Formalized & Verified:**
  1. **Denominator-Three Trigonometric & $\xi_3$ Filtering (`sec:laws`, `sec:common`)**: Exact rational/algebraic verification of $\sin(2\pi a n / 3) = \frac{\sqrt{3}}{2}\xi_3(a)\xi_3(n)$ for $3 \nmid a$ via rational roots-of-unity / square identities in $\mathbb{Q}(\sqrt{3})$, eliminating multiples of $3$ to yield the $(2/3) J_v$ harmonic Euler mass ($J_v = \prod_{p \le v}(1 - 1/p)^{-1}$).
  2. **Dirichlet Character Max-Sum Pólya Truncation & Parity Families (`thm:fixed`, `thm:quad`)**: Exact integer-arithmetic evaluation of $S_\chi(u) = \sum_{n \le u} \chi(n)$ over prime moduli $q \in \{5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41\}$ and quadratic Kronecker characters $\chi_d$, validating odd vs even character symmetry ($S_\chi(q-u) = \chi(-1) S_\chi(u)$? Specifically odd $\chi(-1)=-1$ vs even $\chi(-1)=+1$ vanishing $\sum_{n=1}^{q-1}\chi(n)=0$ and midpoint cancellation!), plus exact $\sin^2$ Pólya Fourier sums!
  3. **Smooth-Band Decomposition & Rational Bessel/Cosh Bounds (`lem:band`, `lem:integral`)**: Exact rational verification of smooth-factor decomposition $\sum_{n \in \mathcal{S}(Y)} f(n)w(n)/n$ into $\mathcal{S}(v)$ and $p \in (v, Y]$ ($H^2/t$ remainder envelope), rational Bessel $I_0$ & $\cosh$ Taylor bound $0 \le \log I_0(u) \le u$, and Fejér-like $K(u) = 1 - \cos(2\pi u) \ge 0$ nonnegativity.
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_large_character_sum_tails.py` -> exact rational Euler products, prime/quadratic character sums, $\xi_3$ squared-norm orthogonality, and band splitting (`OVERALL: ALL PASS`).
  - `lean lean/LargeCharacterSumTails.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
