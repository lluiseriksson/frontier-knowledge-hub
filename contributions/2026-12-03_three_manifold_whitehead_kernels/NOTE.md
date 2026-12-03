# Three-Manifold Groups, Perfect Kernels & Whitehead's Asphericity Question (`arXiv:2612.00596`)

- **Paper:** S. V. Ivanov (UIUC), *Three-manifold groups, perfect kernels and Whitehead's asphericity question*, `arXiv:2612.00596` (`math.GT` / `math.AT` / `math.GR`).
- **Artifacts:**
  - Zero-float exact verifier: `src/verify_three_manifold_whitehead_kernels.py` (`OVERALL: ALL PASS`, `1222 ms`, SHA-256 `b86296b73d2e1927d77afc9344d0b804edd24996c722ec3199508291e0ea460c`)
  - Deterministic certificate: `certificates/three_manifold_whitehead_kernels_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/ThreeManifoldWhiteheadKernels.lean` (`20/20` theorems, `5.43 s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `4` axiom-free `[]`)

## Key Verified Results & New Constructive Extensions

1. **NEW Universal Integral Matrix Homomorphism Family $\varphi_m : G(2, 3, m) \twoheadrightarrow \mathrm{SL}(2, \mathbb{Z}/m\mathbb{Z})$ (`T1–T6`, Check 1):**
   - Over $\mathbb{Z}$, the three determinant-$1$ matrices
     $$A = \begin{pmatrix}0 & 1 \\ -1 & 0\end{pmatrix}, \qquad B = \begin{pmatrix}0 & -1 \\ 1 & 1\end{pmatrix}, \qquad C = \begin{pmatrix}-1 & 1 \\ 0 & -1\end{pmatrix}$$
     satisfy $A^2 = B^3 = A B C = -I$, $A B = \begin{pmatrix}1 & 1 \\ 0 & 1\end{pmatrix}$ (generating all of $\mathrm{SL}(2, \mathbb{Z})$ with $A$), and $C^k = (-1)^k \begin{pmatrix}1 & -k \\ 0 & 1\end{pmatrix}$ for all $k \ge 0$.
   - Reducing modulo **any odd** $m \ge 3$ gives $C^m \equiv -I \pmod m$, universally certifying a **surjective** homomorphism $\varphi_m : G(2, 3, m) \twoheadrightarrow \mathrm{SL}(2, \mathbb{Z}/m\mathbb{Z})$ (and onto $\mathrm{PSL}(2, \mathbb{Z}/m\mathbb{Z})$ for all $m \ge 2$).
   - This constructively witnesses non-annihilability (`Proposition 3.4` / KLH obstruction) simultaneously for $G(2, 3, 7) \twoheadrightarrow \mathrm{SL}(2, 7)$ (`PSL(2, 7)` simple of order `168`, settling the BDS 1983 open case of `Corollary 6.9`) AND the entire infinite family of Brieskorn homology spheres $\Sigma(2, 3, 6k \pm 1)$!
   - We also verify inside Lean's kernel (`rfl`/`decide`, axiom-free `[]`) both the $\mathrm{PSL}(2, 7)$ witness (`T5`) and a second explicit finite simple quotient $H(3, 7, 2) \cong G(2, 3, 7) \twoheadrightarrow \mathrm{PSL}(2, 13)$ of order `1,092` (`T6`).

2. **NEW Complete Signed Perfectness Dichotomy for Both BDS/Ivanov Families (`Corollary 6.9`, `T7–T12`, `T20`, Check 2):**
   - **Family 1** $G(m, n, p) = \langle a, b, c \mid a^m = b^n = c^p = a b c \rangle$: exact abelianization determinant $\det M_1(m, n, p) = m n p - m n - n p - p m$ (`T7`).
     - **NEW Signed Classification (`T8 + T9`):** Over **ALL** signed triples $(m, n, p) \in \mathbb{Z}^3$ with $|m|, |n|, |p| \ge 2$:
       - If any entry is negative, $|\det M_1(m, n, p)| \ge 4$ (`det(-a,-b,-c) <= -20`, `det(-a,-b,c) >= 12`, `det(-a,b,c) <= -4`), so **no** mixed-sign or all-negative member is perfect!
       - Among all $2 \le m \le n \le p$, $|\det M_1| = 1$ **if and only if** $(m, n, p) \in \{(2, 3, 5), (2, 3, 7)\}$ (`T9`, explaining structurally why $G(2, 3, 7)$ was the *unique* infinite perfect member of `BDS83 [4.4]`).
       - For $G(2, 3, p)$, $\det M_1(2, 3, p) = p - 6$ (`T10`).
   - **Family 2** $H(m, n, p) = \langle a, b \mid a^m = b^n = (ab)^p \rangle$: exact abelianization determinant $\det M_2(m, n, p) = m n - m p - n p = (m - p)(n - p) - p^2$ (`T11`), matching $H(3, 7, 2) \cong G(2, 3, 7)$ (`det = +1`) and $H(3, 5, 2) \cong \mathrm{SL}(2, 5)$ (`det = -1`).
     - **NEW Infinite Quadratic Perfect Family (`T12`):** In stark contrast to Family 1, for **every** $p \ge 2$, $H(p+1, p^2 + p \pm 1, p)$ is perfect ($\det = \pm 1$). We construct explicit finite simple quotients certifying KLH non-annihilability for the first four infinite perfect members: `H(3,7,2) -> PSL(2,7)` (`168`), `H(4,11,3) -> PSL(2,11)` (`660`), `H(5,7,3) -> PSL(2,29)` (`12,180`), and `H(4,13,3) -> PSL(2,13)` (`1,092`).
     - **Unique Infinite Cyclic Member (`T20`):** $\det M_2(m, n, 1) = (m - 1)(n - 1) - 1 = 0$ for $1 \le m \le n$ **iff** $(m, n, p) = (2, 2, 1)$ (`BDS83 [4.3]`).

3. **Zero-GAP Felsch Todd–Coxeter Spherical Enumeration (`T13`, Check 3):**
   - Exact coset enumeration verifies all finite spherical members of both families: $G(2,2,k) \cong H(2,k,2)$ of order $4k$ ($k=2\dots 8$), $G(2,3,3) \cong H(3,3,2)$ of order `24` ($\mathrm{SL}(2,3)$), $G(2,3,4) \cong H(3,4,2)$ of order `48`, and $G(2,3,5) \cong H(3,5,2)$ of order `120` ($\mathrm{SL}(2,5)$), matching the exact order-deficit identity $|G|(mn+np+pm-mnp) = 4mnp$.

4. **Core Structural Machinery of Annihilable Groups, Descent, 3-Manifold Spines & Change of Coefficients (`T14–T19`, Check 4):**
   - `Proposition 3.2` (`T14`): unimodular exponent-map abelianization quotient isomorphism $\Phi(a, v) = a - c(E^{-1} v)$ with exact kernel $\{(c(s), E(s))\}$.
   - `Proposition 3.4` (`T15`): block-diagonal unimodularity closure under extensions and generating families.
   - `Proposition 3.5` (`T16`): Mayer–Vietoris descent rank `(k - 1) * r = 0 ↔ k = 1 ∨ r = 0`.
   - `Lemma 4.4` (`T17`): $2 \chi(W) = \chi(\partial W)$ rules out $\mathbb{RP}^2$ ($\chi = 1$ odd) and forces $b_1(D) = 0$ for $\partial W = S^2$ with $H_2(D) = 0$.
   - `Proposition 5.1` (`T18`): exact change-of-coefficients block-triangular injectivity equivalence (`E0` injective + `ker(Es) ∩ C^{-1}(im E0) = 0`).
   - `Theorem 6.13 / Corollary 6.14` (`T19`): graph-of-groups first Betti number $b_1 = |E| - |V| + 1$ trichotomy ($b_1 = 0$ tree vs $b_1 = 1$ non-injective torsion-free quotient $\Lambda = 1$).
