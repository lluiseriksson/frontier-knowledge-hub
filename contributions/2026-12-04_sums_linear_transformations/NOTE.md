# Cycle #390 — arXiv:2612.05519: Sums of Several Linear Transformations

- **Author:** Xiao-Hui Yan (Anhui Normal University)
- **Target:** `arXiv:2612.05519` (`math.CO`) — *Sums of Several Linear Transformations*
- **Contribution Directory:** `contributions/2026-12-04_sums_linear_transformations/`
- **Verifier:** `verify_sums_linear_transformations.py` (pure Python stdlib, **zero floats**, exact integer lattice/quotient group arithmetic, Brunn–Minkowski box & extremal family `I_d, C, J_1`, finite Christ HBL `|H| <= prod |phi_j(H)|^{s_j}` & cyclic Lemma `lem:finite`, Smith Normal Form kernel size `|ker L_i| = d_i`, and exact Ruzsa–Plünnecke / iterated product compression)
- **Formalization:** `SumsLinearTransformations.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Extremal Tightness Witness (`I_d`, Cyclic Shift, Coordinate Sign Flip, `lines 132–157`):**
   - Verified the $k=3$ matrix family $\{\mathcal L_1 = I_d, \mathcal L_2 = C, \mathcal L_3 = J_1\}$ in dimensions $d = 2, 3, 4$: exact coprimality ($PQ \in \operatorname{Mat}_d(\mathbb{Z}) \implies |\det P \det Q| \ge 1$), algebraic irreducibility via sign-conjugates $J_j = C^{j-1} J_1 C^{-(j-1)}$ spanning $x_j e_j = \frac12(x - J_j x)$, and exact extremal box gap $3^d m^d - (3m-2)^d = \Theta_d(m^{d-1}) = \Theta_d(|A|^{1-1/d})$ across $m = 1 \dots 20$.
2. **Finite Abelian Christ HBL Inequality (`Eq. eq:finite-HBL`) & Cyclic Sumset Lemma (`Lem. lem:finite`, `Lem. lem:finite-quotients`):**
   - Exhaustively verified finite subgroup modular identity $|U+V||U\cap V| = |U||V|$, $|\sum \mathcal{L}_i H| \ge |H|$ across all subgroups of $(\mathbb{Z}/q\mathbb{Z})^2$ ($q \in \{3, 4\}$), cyclic sumset product bound $\prod_i |A_i| \le \prod_j |\sum_i T_i A_{i+j}|$ (`eq:cyclic-sets`), and exact `Fraction` cyclic functional HBL over $\mathbb{Z}/3\mathbb{Z}$.
3. **Smith Normal Form Fibre Size, Box Brunn–Minkowski & Critical Overlap (`Lem. lem:box`, `Eq. 841`, `Lem. lem:finite-critical-partition`):**
   - Verified $|\ker(\mathcal L_i : (\mathbb{Z}/36\mathbb{Z})^2 \to (\mathbb{Z}/36\mathbb{Z})^2)| = |\det \mathcal L_i|$ for $\det \in \{1, 2, 3\}$ plus adjugate containment $\ker \subseteq 6 \mathbb{Z}^2$, exact `isqrt`-floored box Brunn–Minkowski in $\mathbb{Z}^2$, and non-subgroup critical partition overlap $a(t) = b(Wt) \in \{4, 8\}$ for $t \in X - X$ on $(\mathbb{Z}/6\mathbb{Z})^2$ with $|X|=8$, $|\operatorname{Stab}(X)|=4$.
4. **Mixed-Radix Injection (`Lem. lem:model`) & Conlon–Lim Theorem (`Thm. thm:main`):**
   - Verified the mixed-radix base identity $b_{j+1} = (2 M_j + 1) b_j$, $2 \sum b_j M_j = b_{h+1} - 1$ with unique balanced decoding across $7 \times 9 \times 5 = 315$ vectors, and $|S(A)|/|A| \ge (6 + 4\sqrt{2}) - O(|A|^{-1/2})$ for $F_1 = I_2, F_2 = \bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr), F_3 = \bigl(\begin{smallmatrix}-2&0\\0&1\end{smallmatrix}\bigr)$ (`det = 1, 1, 2`).
- **Certificate SHA-256:** `7725833a6d8f106fcad418afcb6429a598229def0e741ca435e2dbc6c0846cc3` (`OVERALL: ALL PASS`, `PY_EXIT=0`, `LEAN_EXIT=0`, `20/20`, `0 Classical.choice`).
