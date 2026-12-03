# Explicit Clebsch–Gordan Kernel Basis & Characteristic-Free Syzygy Formalization for `arXiv:2612.02522`

- **Target Paper:** Qingyun Zeng, *Nonflatness of smooth submersions in target dimension at least three*, `arXiv:2612.02522` (`math.AC`, 30 Nov 2026).
- **Headline Improvement (Sharpening Section 3 / `Lemma 3.1` & `Corollary 3.2`):** Zeng establishes the existence of an $N$-dimensional Lefschetz kernel $G_N = \ker\big(L^N : (S_N)_{N-1} \to (S_N)_{2N-1}\big)$ in $S_N = \mathbb{R}[x,y,z]/(x^N, y^N, z^N)$ ($L = x + y + z$) non-constructively via abstract $\mathfrak{sl}_2$-module complete reducibility. We prove the **exact kernel equality** $G_N = \ker(F_{\mathrm{tot}} : (S_N)_{N-1} \to (S_N)_{N-2})$ and construct an **explicit closed-form, $z$-degree-triangular polynomial basis $\{g_0^{(N)}, \dots, g_{N-1}^{(N)}\}$** of $G_N$ for every $N \ge 2$, together with a **characteristic-free $\mathbb{Z}[x,y,z]$ syzygy identity** for $g_0^{(N)}$.

---

## 1. Constructive Clebsch–Gordan Kernel Basis Theorem

Under $S_N \cong V_N^{\otimes 3}$ ($e_i = t^i / i!$), degree $d = N - 1$ carries Cartan weight $-(N - 1)$. Any irreducible $\mathfrak{sl}_2$-summand $W_h$ intersecting weight $-(N - 1)$ satisfies $h \ge N - 1$ and $h \equiv N - 1 \pmod 2$; being annihilated by $E_{\mathrm{tot}}^N$ forces $h < N + 1$, hence **$h = N - 1$ uniquely** (`kernel_lowest_weight_uniqueness`). Consequently:
$$G_N = \ker\!\big(L^N : (S_N)_{N-1} \to (S_N)_{2N-1}\big) = \ker\!\big(F_{\mathrm{tot}} : (S_N)_{N-1} \to (S_N)_{N-2}\big),$$
where $F_{\mathrm{tot}} = \sum_{u \in \{x,y,z\}} \big((N - 1)\partial_u - u\partial_u^2\big)$ acts on monomials as $F(t^i) = i(N - i)t^{i-1}$ (`lowering_differential_formula`).

For each $k \in \{0, 1, \dots, N - 1\}$ (putting $m = N - 1 - k$):
1. **2-Variable Lowest-Weight Vector (`clebsch_gordan_two_var_cancellation`):**
   $$w_m^{(N)}(x, y) = \sum_{i=0}^m (-1)^i c_{m,i}^{(N)} x^i y^{m-i}, \qquad c_{m,0}^{(N)} = 1,\quad c_{m,i}^{(N)} = c_{m,i-1}^{(N)} \frac{(m - i + 1)(N - m + i - 1)}{i(N - i)}.$$
2. **3-Variable Clebsch–Gordan Coupling (`clebsch_gordan_three_var_cancellation`):**
   $$g_k^{(N)}(x, y, z) = \sum_{r=0}^k (-1)^r \alpha_{k,r}^{(N)} (x + y)^r w_m^{(N)}(x, y) z^{k-r}, \qquad \alpha_{k,0}^{(N)} = 1,\quad \alpha_{k,r}^{(N)} = \alpha_{k,r-1}^{(N)} \frac{(k - r + 1)(N - k + r - 1)}{r(2k - r + 1)}.$$
3. **Constructive Linear Independence (`triangular_linear_independence`):** $\deg_z(g_k^{(N)}) = k$ for $k = 0, \dots, N - 1$, certifying $\dim G_N \ge N$ elementarily without complete reducibility.
4. **Characteristic-Free Integer Syzygy (`char_free_integer_syzygy_g0`):** For $k = 0$, $g_0^{(N)} = \sum_{i=0}^{N-1} (-1)^i x^i y^{N-1-i}$ obeys the exact $\mathbb{Z}[x, y, z]$ identity
   $$L^N g_0^{(N)} = (-1)^{N-1} x^N Q_N + y^N Q_N + z^N g_0^{(N)}, \qquad Q_N = \sum_{m=0}^{N-1} L^m z^{N-1-m} \in \mathbb{Z}[x, y, z]_{N-1}.$$

---

## 2. Independent Zero-Float Verification & Lean 4.36.0 Formalization

- **Pure-stdlib zero-float verifier:** [`src/verify_smooth_submersion_nonflatness_syzygies.py`](src/verify_smooth_submersion_nonflatness_syzygies.py) (`python -W error`, `ELAPSED_MS = 555`, `OVERALL: ALL PASS`)
  - Constructed and verified all `54` explicit 4-term polynomial syzygies $\kappa_{N, k}$ across $N = 2..10$ (`F_tot = 0`, exact zero remainder mod $(x^N, y^N, z^N)$, exact $z$-degree $k$, exact 4-term division identity in $\mathbb{Q}[x,y,z]$) + all `9` characteristic-free $\mathbb{Z}[x,y,z]$ syzygies for $g_0^{(N)}$.
  - Verified $\mathfrak{sl}_2$ commutators on $V_N$ ($N = 2..10$), `21` exact RREF injectivity checks for $d \le N - 2$ ($N = 2..7$), `6` full subspace equalities $\ker(L^N) = \ker(F_{\mathrm{tot}}) = \operatorname{span}\{g_0^{(N)}, \dots, g_{N-1}^{(N)}\}$, and `69` Hilbert palindromic symmetry checks.
  - **Deterministic SHA-256 certificate:** `e0dc93f28e52e3dd6048a6c8cbd12561d2611db212714ebb52f320ea97dd3909` ([`certificates/smooth_submersion_nonflatness_syzygies_cert.json`](certificates/smooth_submersion_nonflatness_syzygies_cert.json)).
- **Zero-dependency Lean 4.36.0 proof:** [`lean/SmoothSubmersionNonflatnessSyzygies.lean`](lean/SmoothSubmersionNonflatnessSyzygies.lean) (`20/20` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
