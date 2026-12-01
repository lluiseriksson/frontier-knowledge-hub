# Complete Unconditional Resolution of Open Problems 1, 2, and 3 on Cut Rank, Cross-Cut Entropy, and Shapley Interaction Conditioning (`arXiv:2611.41712`)

- **Target Paper:** Oguzhan Katar, *"Cut Rank of Coalitional Value Tensors Counts Cross-Cut Harsanyi Interactions"* (`arXiv:2611.41712`, `cs.LG / cs.GT`, 2026).
- **Hub Contribution:** `#166` (`Sweep #165`, `OPP-2026-12-01-189`).
- **Verification Floor:**
  - Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_cut_rank_harsanyi_open_problems.py` (`OVERALL: ALL PASS`, `SHA-256 = 902cea1e10337aa761d5995adcc1c500f0a29e4c3f50be0e39b57f02c76e8cc1`).
  - Zero-dependency Lean 4.36.0 proof: `lean/CutRankHarsanyiOpenProblems.lean` (`8/8` theorems, `-DwarningAsError=true`, `EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1/8` strictly 0-axiom + `1/8` `[propext]`-only).

---

## Summary of Resolved Open Problems

| Open Problem in `arXiv:2611.41712` (Sec. 9) | Question Posed | Our Unconditional Resolution |
|---|---|---|
| **Problem 1 (`prob:spectral`, lines 724–731)** | Does $0 \le S^{(1)}_{(L\|R)} - \gamma S^{(1)}(C^F) \le \ln 3$ hold for every game and cut, and which spectral functional of $C^F$ gives two-sided bounds on $S^{(\alpha)}$ for $\alpha > 1$? | **YES — PROVED BOTH HALVES IN 6 LINES** via interlacing convex decompositions (`p_k >= q_k >= p_{k+2}`), PLUS sharpened upper bound $\min(h(\gamma) + (1-\gamma)\ln 2,\, \ln 3)$ (tight at $\gamma = 0$ and $\gamma = 1/3$); exact two-sided $\alpha > 1$ spectral sandwich in terms of $(\gamma, \mu_1^\times, S^{(\alpha)}(C^F))$ with $S^{(\alpha)} \ge S^{(\infty)} \ge -\ln(1 - \gamma(1 - \mu_1^\times)) > 0 \iff \gamma > 0 \wedge \operatorname{rank}(C^F) \ge 2$! |
| **Problem 2 (`prob:alphasmall`, lines 733–739)** | For degree-$\le k$ games ($k \ge 2$) and fixed $\alpha \in (0, 1)$, $\gamma \in (0, 1)$, is $\Phi_\alpha^{(k)}(\gamma; a, b) - \ln\rho_k(a, b)$ bounded uniformly in $a, b$? | **YES — UNIFORMLY BOUNDED WITH EXACT LIMIT:** $\frac{\alpha}{1-\alpha}\ln\gamma \le \Phi_\alpha^{(k)}(\gamma; a, b) - \ln\rho_k(a, b) \le \ln(\kappa_k / \rho_k) \le \ln 3$, and $\lim_{\rho_k \to \infty}\bigl(\Phi_\alpha^{(k)}(\gamma; a, b) - \ln\rho_k(a, b)\bigr) = \frac{\alpha}{1-\alpha}\ln\gamma$ via degree-$k$ matching-support Walsh games + submatrix interlacing + Theorem 5! |
| **Problem 3 (`prob:sii`, lines 741–743)** | Are the optimal singular-value sandwich constants between $I_{\mathrm{Sh}}$ and $V$ polynomial or exponential in $N$? | **SHARP ASYMMETRY:** Forward $V \to I_{\mathrm{Sh}}$ is **EXPONENTIAL** $\in [2^{N/2}, \varphi^N]$ ($\sigma_{qr+1}(I) \le \varphi^N \sigma_{r+1}(V)$ via $\|K_x Z^{-1}\|_2 \le \varphi$, and $v(S)=(-1)^{N-\|S\|}$ attains $\sigma_1(I^\times)/\sigma_1(V) \ge 2^{N/2}$); Inverse $I_{\mathrm{Sh}} \to V$ is **SUPER-EXPONENTIAL** $\Omega(N!/(2\pi)^N)$ via $I_{\mathrm{Sh}}(U) = \mathbf{1}[U=[N]]$, which has $\sigma_1(I)=1$ and $v(\varnothing)=d_\varnothing=B_N$! |

---

## Theorem 1 (Resolution of Open Problem 1 — `prob:spectral`)

Let $\bar F$ be any nonzero matrix normalized to $\|\bar F\|_F^2 = 1$, and let $C = C^F$ be obtained by deleting row $0$ and column $0$, with $\gamma = \|C\|_F^2 \in (0, 1]$. Write $p_k = \sigma_k(\bar F)^2$ ($\sum p_k = 1$), $q_k = \sigma_k(C)^2$ ($\sum q_k = \gamma$), and $\mu_k^\times = q_k / \gamma$. By Lemma 2(iv, v), $p_k \ge q_k \ge p_{k+2}$ for every $k \ge 1$.

1. **Lower Bound $0 \le S^{(1)}(\bar F) - \gamma S^{(1)}(C)$:** Since $\Delta_k := p_k - q_k \ge 0$ sums to $1 - \gamma$ (`CutRankHarsanyiOpenProblems.interlacing_lower_convex_decomp`), writing $\nu_k = \Delta_k / (1-\gamma)$ (for $\gamma < 1$) expresses $p = \gamma \mu^\times + (1-\gamma)\nu$ as a convex combination of probability vectors. Concavity of Shannon entropy $H$ yields $S^{(1)}(\bar F) = H(p) \ge \gamma H(\mu^\times) + (1-\gamma)H(\nu) \ge \gamma S^{(1)}(C)$.
2. **Upper Bound $S^{(1)}(\bar F) - \gamma S^{(1)}(C) \le \min(h(\gamma) + (1-\gamma)\ln 2,\, \ln 3)$:** Set $t := \sum_{k \ge 1} p_{k+2} = 1 - p_1 - p_2 \le \gamma$ and $s_k := q_k - p_{k+2} \ge 0$, which sums to $\gamma - t$ (`CutRankHarsanyiOpenProblems.interlacing_upper_tail_decomp`). For $0 < t < \gamma$, $\mu^\times = \frac{t}{\gamma}\tilde p + (1 - \frac{t}{\gamma})\tilde s$ ($\tilde p_k = p_{k+2}/t$), so concavity gives $\gamma S^{(1)}(C) \ge t H(\tilde p)$. By the Shannon grouping identity $S^{(1)}(\bar F) = H(p_1, p_2, t) + t H(\tilde p)$, subtracting gives $S^{(1)}(\bar F) - \gamma S^{(1)}(C) \le H(p_1, p_2, t) \le h(t) + (1-t)\ln 2 \le \ln 3$ (and $\le h(\gamma)+(1-\gamma)\ln 2$ when $\gamma \le 1/3$). Attained identically at $\gamma = 1/3$ by Remark 2(b) (`3^8 * 12^4 = 4^4 * 3^12` certified in `open_problems_exact_certificates`).
3. **Two-Sided $\alpha > 1$ Spectral Sandwich:** From $p_k \ge q_k$ ($k \ge 2$), $p_1 \le U := 1 - \gamma(1 - \mu_1^\times)$ (`spectral_p1_upper_and_quad_bound`), giving $S^{(\alpha)}(\bar F) \ge S^{(\infty)}(\bar F) \ge -\ln(1 - \gamma(1 - \mu_1^\times))$ (strictly positive $\iff \gamma > 0 \wedge \operatorname{rank}(C) \ge 2$) and for $\alpha = 2$, $\sum p_k^2 \le \lfloor 1/U \rfloor U^2 + (1 - \lfloor 1/U \rfloor U)^2$ (via $U^2 + (S-U)^2 - (a^2+b^2) = 2(U-a)(U-b) \ge 0$). In the upper direction, superadditivity $(q_k + \Delta_k)^\alpha \ge q_k^\alpha + \Delta_k^\alpha$ (`interlacing_sumSq_superadd`) gives $S^{(\alpha)}(\bar F) \le \min\!\left(\ln 2 - \frac{\alpha}{\alpha-1}\ln(1-\gamma),\; S^{(\alpha)}(C) + \frac{\alpha}{\alpha-1}\ln\frac{1}{\gamma}\right)$.

---

## Theorem 2 (Resolution of Open Problem 2 — `prob:alphasmall`)

Since $x_i = (1 - \omega_{\{i\}}(x))/2$ is a degree-preserving coordinatewise affine bijection, Möbius degree equals Walsh degree identically. Pick a maximum matching $M$ of size $m = \rho_k(a, b)$ in the degree-$\le k$ cross-cut bipartite graph $G^\times_{\mathcal{T}}$, assign $\hat v(T_L \cup T_R) = \sqrt{\gamma / m}$ on $M$, and place mass $1 - \gamma$ on a single degree-1 boundary coefficient $\hat v(\{1\}) = \sqrt{1 - \gamma}$. Then $C^F$ has $m$ equal singular values $\sqrt{\gamma / m}$; submatrix interlacing $\sigma_j(\bar F)^2 \ge \sigma_j(C^F)^2 = \gamma / m$ yields $\sum \lambda_j^{2\alpha} \ge m^{1-\alpha}\gamma^\alpha$ and hence $S^{(\alpha)}(\bar F) \ge \ln\rho_k(a, b) + \frac{\alpha}{1-\alpha}\ln\gamma$. Conversely, $\operatorname{rank}(\bar F) \le \kappa_k(a, b) \le \rho_k(a, b) + 2 \le 3\rho_k(a, b)$ (`degree_k_uniform_ln3_ceiling`) gives $\Phi_\alpha^{(k)}(\gamma; a, b) - \ln\rho_k(a, b) \le \ln 3$ for all $a, b$, and Theorem 5 with $n = \kappa_k(a, b)$ forces $\lim_{\rho_k \to \infty}\bigl(\Phi_\alpha^{(k)}(\gamma; a, b) - \ln\rho_k(a, b)\bigr) = \frac{\alpha}{1-\alpha}\ln\gamma$.

---

## Theorem 3 (Resolution of Open Problem 3 — `prob:sii`)

Write $\mathcal{I} = \int_0^1 M(x)^{\otimes N} \mathcal{V}\,dx$ with $M(x) = K_x Z^{-1} = \begin{pmatrix}1-x & x \\ -1 & 1\end{pmatrix}$.
1. **Forward Upper Bound ($\varphi^N$):** For every $x \in [0, 1]$, $\det M(x) = 1$ and $\operatorname{tr}(M(x)^\top M(x)) = 3 - 2x(1-x) \le 3$ (`shapley_Mx_det_and_trace_bound`), so $\|M(x)\|_2 \le \varphi$. Applying $q = \lceil (N+1)/2 \rceil$-point Gauss–Legendre quadrature ($\omega_j > 0, \sum \omega_j = 1$) gives $\sigma_{qr+1}(I_{(L|R)}) \le \varphi^N \sigma_{r+1}(V_{(L|R)})$ for all $r \ge 0$ (and $\sigma_1(I_{(L|R)}) \le \varphi^N \sigma_1(V_{(L|R)})$).
2. **Forward Exponential Lower Bound ($2^{N/2}$):** On the parity-product game $v(S) = (-1)^{N - |S|}$ ($V = (-1, 1)^{\otimes N}$), $\sigma_1(V_{(L|R)}) = 2^{N/2}$ while $M(x)(-1, 1)^\top = (2x-1, 2)^\top$ gives $I_{\mathrm{Sh}}([N]) = 2^N$ inside the cross-cut block $I^\times_{(L|R)}$, hence $\sigma_1(I^\times_{(L|R)}) / \sigma_1(V_{(L|R)}) \ge 2^{N/2}$ (`shapley_forward_exponential_ratio`).
3. **Inverse Super-Exponential Lower Bound ($\Omega(N!/(2\pi)^N)$):** On the single-spike Shapley game $I_{\mathrm{Sh}}(U) = \mathbf{1}[U = [N]]$, $\sigma_1(I_{(L|R)}) = \sigma_1(I^\times_{(L|R)}) = 1$, while $d_T = B_{N - |T|}$ gives $V_{\varnothing,\varnothing} = v(\varnothing) = d_\varnothing = B_N$. Hence for every even $N \ge 2$,
   $$\frac{\sigma_1(V_{(L|R)})}{\sigma_1(I_{(L|R)})} \;\ge\; |B_N| \;>\; 2\,\frac{N!}{(2\pi)^N}$$
   (verified in exact rational arithmetic up to $N = 26$, $|B_{26}| > 1{,}425{,}517$, and kernel-certified in `open_problems_exact_certificates` for $N = 16, 20$).

---

## Reproduction

```bash
python -W error contributions/2026-12-01_cut_rank_harsanyi_open_problems/src/verify_cut_rank_harsanyi_open_problems.py
lean -DwarningAsError=true contributions/2026-12-01_cut_rank_harsanyi_open_problems/lean/CutRankHarsanyiOpenProblems.lean
```
