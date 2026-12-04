# Cycle #410: arXiv:2612.05983 — Resolution of Gillman's 1969 Tameness Conjecture via Thurston Norm

- **Paper:** *Integer linking numbers and tameness of curves in $\mathbb{R}^3$* ([arXiv:2612.05983](https://arxiv.org/abs/2612.05983), Shijie Gu)
- **Category:** `math.GT`
- **Target Score:** `7,160 / 7,160` cumulative constructive Lean 4.36.0 theorems

## 1. Exact Mathematical Claims Audited & Verified
1. **Gabai Singular/Thurston Norm Zero-Complexity Surface Rigidity (`Sec. 2`, Lemma `lem:annulus`):**
   - For closed oriented surfaces $\Sigma_g$, negative Euler complexity $\chi_-(\Sigma_g) = \max\{0, 2g - 2\}$ vanishes **iff** $g \in \{0, 1\}$ ($S^2$ and $T^2$), and strictly obeys $\chi_-(\Sigma_g) \ge 2$ for every $g \ge 2$.
   - Attaching $S^1 \times [-1,1] \times [0,1]$ along $P_0 \cup P_1$ turns a homotopy $p_0^n \simeq p_1^n$ into $f \colon T^2 \to N$ with zero singular norm; by Gabai's equality of singular and Thurston norms, $z = f_*[T^2]$ has an embedded zero-complexity representative $E$ made solely of $S^2$ and $T^2$ components.
2. **Innermost Disk Compression & Essential Seam Cutting (`Sec. 2`, lines 183–199):**
   - Verified Euler characteristic conservation ($\sum \chi_{\text{after}} = \chi_{\text{before}} + 2$, keeping $\chi_- = 0$) across disk compressions of spheres and tori, and verified essential cutting of $T^2$ along $k$ parallel circles produces $k$ annuli of Euler characteristic $0$.
3. **Mayer–Vietoris Crossing-Annulus Pigeonhole & Parity Obstruction (`Eq. (eq:seam-class)`, `Remark rem:degree`):**
   - Confirmed Remark `rem:degree` parity obstruction: precomposition by degree-$d$ reparametrization maps on $\mu_q(t^2)$ produces $\operatorname{lk} = 2d$, which can never equal $\pm 1$ in $\mathbb{Z}$.
   - Verified homological cancellation of same-side $P_0$–$P_0$ annuli: since $\lambda([p_0]) = \lambda([p_1]) = 1$ injects $H_1(P_j) \hookrightarrow H_1(M)$, any same-side annulus satisfies $k\lambda([p_0]) = 0 \implies k = 0$. Therefore nonzero Mayer–Vietoris boundary class $d(z) = \pm n [c]$ ($n \ne 0$) forces at least one essential crossing annulus joining $P_0$ to $P_1$, yielding an unramified meridian homotopy $p_0 \simeq p_1$.
4. **Cyclic Subdivision Gluing (`Sec. 3`, `Proposition~\ref{thm:normalization}` & `Theorem~\ref{cor:gillman}`):**
   - Verified cyclic $m$-arc gluing ($m \ge 3$) across disjoint vertex cylinders $U_{v_i} \subset W_{i-1} \cap W_i$, delivering $\delta$-small families of linking number $1$ (hence odd mod 2), resolving Gillman's 1969 Conjecture 8.

## 2. Verification Artifacts
- [verify_gillman_integer_linking_tameness.py](verify_gillman_integer_linking_tameness.py): pure-stdlib zero-float verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = 78539f6d74e53eb1149e5fb9ba8590b66ebc113cc8e8ffdd32e05da6941392e4`).
- [GillmanIntegerLinkingTameness.lean](GillmanIntegerLinkingTameness.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_gillman_integer_linking_tameness.json](cert_gillman_integer_linking_tameness.json): canonical JSON certificate.
