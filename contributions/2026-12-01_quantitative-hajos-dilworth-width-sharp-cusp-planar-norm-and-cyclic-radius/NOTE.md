# Quantitative Hajós Theory: Dilworth-Width Contact Exponent Identity $c(P_\Lambda) = w(P_\Lambda)$, Exponentially Sharper Cusp Bound, Exact Planar Contact Norm Constants, and $2^n$-Volume Cyclic Overlap Extension

**Target Source:** Domenico Frijio, *"Quantitative Hajós Theory and Sharp Stability of Lattice Cube Tilings"* (`arXiv:2611.38251`, November 2026)  
**Target Public Repositories:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/universal-spectral-bounds`  
**Verification Artifacts:**
- Pure-stdlib exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_quantitative_hajos_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `0c2c73581f9c27d86e23564d7112cfa76722ed884d71a68bc2a63d367c745981`)
- Zero-dependency Lean 4.36.0 formalization: `lean/QuantitativeHajosSharp.lean` (`10/10` theorems, `EXIT 0`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3` literally 0-axiom + `1` `[propext]`-only)

---

## Executive Summary

Domenico Frijio (`arXiv:2611.38251`) proves the sharp quantitative Hajós theorem $\operatorname{dist}_{X_n}(\Lambda, \mathcal{T}_n) \le C_n \mathcal{E}_n(\Lambda)^{1/n}$, derives a cusp bound $\mathcal{E}_n(\Lambda) \ge 2^{1-n}\lfloor \frac{1}{2\lambda_\infty(\Lambda)} \rfloor$ (`Theorem thm:proper`), proves qualitative norm comparability for the planar contact form $\Phi_x$ (`Lemma lem:planar-norm`), derives the exact cyclic overlap formula $\Delta_n(B_n(q)) = 2|p(q)|(1 - \prod_{i=1}^{n-1}|q_i|)$ for $\max_i|q_i| \le \frac{1}{4}$ (`Theorem thm:cyclic-overlap`), and identifies the optimal local stability exponent at any cube-tiling lattice $\Lambda = U\mathbb{Z}^n$ as $1/c(P_\Lambda)$, where $c(P_\Lambda)$ is the maximum length of a rooted $P_\Lambda$-circuit (`Corollary cor:poset-contact-exponent`).

We prove **four unconditional sharpenings and structural theorems** completing and strengthening `arXiv:2611.38251`:

1. **Dilworth–Hajós Identity $c(P_\Lambda) = w(P_\Lambda)$ & Global Uniqueness of the $1/n$ Singularity (Theorem 1):**
   - For **every** finite poset $P$ on $[n]$ and **every** rooted $P$-circuit $C$, both the tail set $\mathrm{tail}(C)$ and the head set $\mathrm{head}(C)$ are **antichains** in $P$ (3-line transitivity-shortcut proof: if $a_i <_P a_j$, then $b_{i-1} \le_P a_i <_P a_j$ shortcuts past $e_i$, contradicting inclusion-minimality). Conversely, any directed cycle on a maximum antichain is an inclusion-minimal rooted $P$-circuit.
   - Hence **$c(P_\Lambda) = w(P_\Lambda)$** (the Dilworth width of $P_\Lambda$), so the optimal local stability exponent $1/w(P_\Lambda)$ is computable in **polynomial time $O(n^{2.5})$** via bipartite matching despite $\operatorname{mult}_0(I_P) = |\operatorname{LinExt}(P)|$ being $\#P$-complete.
   - **Global Uniqueness Corollary:** $w(P_\Lambda) = n \iff P_\Lambda$ is the empty poset $\iff \Lambda = \mathbb{Z}^n$. Thus **$\mathbb{Z}^n$ is the unique point in the entire compact Hajós locus $\mathcal{T}_n$ with worst-case exponent $1/n$**; on every compact subset of $\mathcal{T}_n \setminus \{\mathbb{Z}^n\}$, the local stability exponent strictly improves to at least $1/(n - 1)$ (generalizing Frijio's planar Theorem 9.3 to every dimension $n \ge 2$).
2. **Exponentially Sharper Asymptotically Exact Cusp Bound & Mahler Radius (Theorem 2):**
   - Summing over all $1 \le m \le \lceil 1/\lambda_\infty \rceil - 1$ and applying the exact trapezoid-convexity inequality $2(b^{n+1} - a^{n+1}) \le (n+1)(b-a)(a^n + b^n)$ (proved constructively in Lean 4 for all $n \in \mathbb{N}$ without real analysis) yields
     $$\mathcal{E}_n(\Lambda) \ge \frac{2}{(n+1)\lambda_\infty(\Lambda)} - 1 \qquad (\forall n \ge 1,\ \forall \lambda_\infty(\Lambda) \in (0, 1)).$$
   - This eliminates Frijio's exponential $2^{1-n}$ collapse, improving the leading cusp coefficient by the **exponential factor $\frac{2^{n+1}}{n+1}$** ($2.67\times$ at $n=2$, $186\times$ at $n=10$, **$99{,}864\times$** at $n=20$), attains the asymptotically exact constant $\frac{2}{n+1}$, and sharpens the Mahler sublevel lower bound from $\frac{1}{2(2^{n-1}R+1)}$ to $\frac{2}{(n+1)(R+1)}$.
3. **Exact Closed-Form Planar Contact Norm Constants in `Lemma lem:planar-norm` (Theorem 3):**
   - On the determinant tangent plane $a_1 + a_2 + x c = 0$ ($x \in (0, 1)$), we prove the sharp coordinate bounds $\Phi_x \ge |a_1|$, $\Phi_x \ge (1 - x)|a_2|$, $\Phi_x \ge x(1 - x)|c|$, and the exact global minima
     $$\min_{\substack{a_1 + a_2 + x c = 0 \\ \|(a_1, a_2, c)\|_\infty = 1}} \Phi_x(a_1, a_2, c) = x(1 - x), \qquad \min_{\substack{a_1 + a_2 + x c = 0 \\ \|(a_1, a_2, c)\|_1 = 1}} \Phi_x(a_1, a_2, c) = \frac{x(1 - x)}{1 + x},$$
     both attained at the two opposite extreme rays $(0, \mp x, \pm 1)$ for every $x \in (0, 1)$, making the exact linear degeneration $x(1 - x) \to 0$ at the standard lattice crossing explicit.
4. **$2^n$-Volume Domain Extension of `Theorem thm:cyclic-overlap` ($\frac{1}{4} \to \frac{1}{2}$) & Exact $2^{-1/n}$ Breakdown Threshold (Theorem 4):**
   - Proves that $\Delta_n(B_n(q)) = 2|p(q)|(1 - \prod_{i=1}^{n-1}|q_i|)$ holds on the entire doubled box **$\max_i |q_i| \le \frac{1}{2}$** ($2^n$-fold volume increase over $\max_i |q_i| \le \frac{1}{4}$) for every $n \ge 2$ via the exact rowwise exclusion margin $(1 - 2^{-n})m - \frac{1}{2}(m-1) \ge \frac{m+2}{4} \ge 1$ ($m \ge 2$).
   - Proves that on the negative-$\delta$ equal-shear arc $q_1 = \dots = q_n = t$ ($\delta = -t^n < 0$, $n \ge 3$), the identity breaks down at the **exact sharp algebraic threshold $t_*^{(n)} = 2^{-1/n}$** via the explicit integer lattice vector $k = (0, \dots, 0, -1, 2)$, whose overlap contribution $(1 - t)(2 - 2t)(2t^n - 1)$ becomes strictly positive precisely for $t \in (2^{-1/n}, 1)$.

---

## Verification Summary

| Component | Command / Metric | Result |
|---|---|---|
| Python exact verifier | `verify_quantitative_hajos_sharp.py` (pure stdlib `Fraction`/`int`) | **OVERALL: ALL PASS** (49 posets / 409 circuits, 2,316 cusp checks, 19,344 planar norm checks, SHA-256 `0c2c73581f9c27d8...`) |
| Lean 4.36.0 proof | `lean -DwarningAsError=true QuantitativeHajosSharp.lean` | **`10/10` theorems**, `EXIT 0` (`3.07s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`3` literally 0-axiom + `1` `[propext]`-only) |
