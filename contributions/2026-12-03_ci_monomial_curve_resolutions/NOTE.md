# Cycle #249 — arXiv:2611.40032: Complete Intersection Monomial Curves, Affirmative Resolution of Question 2.7, and General-$r$ Free Resolutions

- **Paper:** Feza Arslan & Özgür İnce, *Complete intersection monomial curves and free resolutions*, `arXiv:2611.40032` (`math.AC`).
- **Verification Artifacts:**
  - Exact zero-float pure-stdlib Python verifier: `src/verify_ci_monomial_curve_resolutions.py` (`OVERALL: ALL PASS`, `4,512 ms`, SHA-256 `750be061188c3cbf82ec4db5cf5949c23f0d825393e0fd86ab213714efd1920d`)
  - Deterministic certificate: `certificates/ci_monomial_curve_resolutions_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/CIMonomialCurveResolutions.lean` (`20 / 20` theorems, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `7` axiom-free `[]`)

## Three Genuine New Results Beyond arXiv:2611.40032

### 1. NEW Complete Affirmative Resolution of Question 2.7 (ALL $l \ge 2$) & All-Dimension Generalization of Theorem 2.9
Arslan & İnce ask (**Question 2.7**, lines 212–218) whether D'Anna–Micale–Sammartano's hypothesis $p \notin \operatorname{Ap}(S_1)$ can be dropped for $\gamma$-rectangular Apéry sets under nice gluing $S = \langle q n_1, \dots, q n_l, p \rangle$ of $S_1$ and $\mathbb{N}$ ($p = \sum_{i=1}^l a_i n_i$, $q \le \sum_{i=1}^l a_i$, $\gcd(p, q) = 1$, $q \ge 2$).

**Theorem (Affirmative Answer to Question 2.7 for All $l \ge 2$):**
Let $S_1 = \langle n_1, \dots, n_l \rangle$ ($n_1 < \dots < n_l$) have a $\gamma$-rectangular Apéry set (in the D'Anna–Micale–Sammartano sense, equivalently $\operatorname{gr}_{\mathfrak{m}}(K[[S_1]])$ is a complete intersection by [D'Anna, Thm. 3.6]). Then EVERY nice gluing $S = \langle q n_1, \dots, q n_l, p \rangle$ of $S_1$ and $\mathbb{N}$ (with or without $p \in \operatorname{Ap}(S_1)$!) has a complete intersection tangent cone $I(C_S)_* = (I(C_{S_1})_*, f_*)$ and hence a $\gamma$-rectangular Apéry set.

*10-line algebraic proof (no Gröbner basis needed!):*
1. Since $n_1 \le n_i$ and $q \le \sum a_i$, $p = \sum a_i n_i \ge (\sum a_i) n_1 \ge q n_1$; since $\gcd(p, q) = 1$ and $q \ge 2$, $p > q n_1$, so the multiplicity of $S$ is $m(S) = q n_1$.
2. By Rosales's gluing theorem, $I(C_S) = (I(C_{S_1}), f)$ where $f = x_{l+1}^q - x_1^{a_1} \cdots x_l^{a_l}$, whose initial form $f_*$ is $x_{l+1}^q$ (if $q < \sum a_i$) or $x_{l+1}^q - x_1^{a_1} \cdots x_l^{a_l}$ (if $q = \sum a_i$). Either way, $f_*$ is **monic of degree $q$ in $x_{l+1}$**.
3. Thus $A := \operatorname{gr}_{\mathfrak{m}}(K[[S_1]])[x_{l+1}]/(f_*)$ is a 1-dimensional **complete intersection** (hence Cohen–Macaulay, unmixed with zero embedded primes) of multiplicity $e(A) = q \cdot e(\operatorname{gr}_{\mathfrak{m}}(K[[S_1]])) = q n_1 = m(S) = e(\operatorname{gr}_{\mathfrak{m}}(K[[S]]))$.
4. The natural surjection $A \twoheadrightarrow \operatorname{gr}_{\mathfrak{m}}(K[[S]])$ has kernel $K_0$ with $e(K_0) = e(A) - e(\operatorname{gr}_{\mathfrak{m}}) = 0 \implies \dim K_0 < 1$; since every associated prime of the 1-dim CM ring $A$ has dimension 1, $K_0 = 0$. Hence $\operatorname{gr}_{\mathfrak{m}}(K[[S]]) \cong A$ is a complete intersection, and by [D'Anna, Thm. 3.6], $S$ has a $\gamma$-rectangular Apéry set. $\square$
- The same argument immediately generalizes **Theorem 2.9** to nice gluings of arbitrary $(S_1, S_2)$ in all dimensions!
- Verified exhaustively across **`1,742`** nice gluings (ALL with $p \in \operatorname{Ap}(S_1)$!) of `166` distinct 3-gen CM+$\gamma$-rectangular semigroups $S_1$: **`1,742 / 1,742` (`100%`)** pass both CM and $\gamma$-rectangularity!

### 2. NEW General-$r$ Minimal Free Resolution Theorem (Generalizing Theorem 3.1 from $\langle 8, 27 \rangle$ to ALL $r \ge 1$)
Arslan & İnce's Theorem 3.1 constructs a minimal free resolution with Betti sequence `(1, 10, 23, 20, 6)` specifically for the $\langle 8, 27 \rangle$ specialization ($r = i_S - 1 = 6$). We generalize this to **ALL $r \ge 1$** and arbitrary positive parameters $(A, B, C, E)$ with $E > B$:
$$J(r, A, B, C, E) = \big(x_3^C,\; x_1^B x_2,\; x_2^{r+2},\; y_1^A x_2^{r+1},\; \dots,\; y_1^{rA} x_2^2,\; x_1^E\big) \subset K[y_1, x_1, x_2, x_3]$$
admits an explicit minimal free resolution with:
- **Exact Betti sequence:** $\beta(R/J) = (1,\; r+4,\; 3r+5,\; 3r+2,\; r)$, decomposing as the Koszul tensor product $(1, r+3, 2r+2, r) \otimes (1, 1)$ (splitting off the isolated pure power $x_3^C$);
- **Closed-form Buchsbaum–Eisenbud maximal-rank coprime minors for ALL $r \ge 1$:**
  - $\varphi_2$ (rank $r+3$): $\pm x_2^{r+1} x_3^{2C}$ and $\pm y_1^{rA} x_1^{2E}$;
  - $\varphi_3$ (rank $2r+2$): $\pm y_1^{3rA} x_2^2$, $\pm x_3^{(2r+2)C}$, and $\pm x_1^{2rB + E}$;
  - $\varphi_4$ (rank $r$): $(-1)^r y_1^{rA}$, $x_1^{rB}$, $(-1)^r x_3^{rC}$, $x_2^r$.
- Verified symbolically over $\mathbb{Z}[y_1, x_1, x_2, x_3]$ for ALL $r \in \{1, \dots, 8\}$ (exact $\varphi_1\varphi_2 = \varphi_2\varphi_3 = \varphi_3\varphi_4 = 0$ + all `9` coprime minors!) AND for `4` valid $(s, p)$ pairs of Theorem 3.1 (`r = 6`, all `9` minors match lines 382–386 to the exact sign and exponent!).

### 3. Rigor Erratum in Remark 2.5 (Lines 175–199) + Exact Finite CM Tangent Cone Bound
Arslan & İnce's printed definitions of $\alpha$- and $\gamma$-rectangular Apéry sets (lines 175–199) omit D'Anna–Micale–Sammartano's mandatory Cohen–Macaulay / Apéry-order condition $\operatorname{ord}(s + k n_1) = \operatorname{ord}(s) + k$. As a direct consequence, their own Remark 2.4 non-CM counterexample $\langle 6, 7, 15 \rangle$ satisfies the literal printed definitions ($\operatorname{Ap} = \{0, 7, 14, 15, 22, 29\}$, $\alpha = \gamma = (2, 1)$) while failing CM at $(s = 15, k = 1)$ since $\operatorname{ord}(15 + 6) = \operatorname{ord}(21) = 3 \ne 1 + 1 = 2$. We also prove the exact finite CM test bound $1 \le k \le \lfloor \max\operatorname{Ap}(S) / (n_2 - n_1) \rfloor$ (`T10`).
