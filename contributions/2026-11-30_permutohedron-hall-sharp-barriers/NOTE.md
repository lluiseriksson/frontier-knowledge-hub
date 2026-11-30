# Exact 21.6x Window Compression, Infinite-Support Farkas Barriers, and Universal Normalized-Matching Failure for the Face Lattice of the Permutohedron

- **Contribution ID:** `OPP-2026-11-30-20` (Contribution #14, MSI `knowledge-scout` handoff)
- **Target Paper:** Giovanni Rossi, *"Hall's condition between adjacent levels of the face lattice of the permutohedron"*, `arXiv:2611.34537v1` (Nov 2026)
- **Author:** Lluis Eriksson (`editor@airr.science`, Independent Researcher, Östersund, Sweden)
- **Licenses:** `MIT` (code & Lean), `CC-BY-4.0` (mathematical note)
- **Linked `lluiseriksson` Repos:** `strongly-poly-lp-certificates`, `combinatorial-submodular-maxcut-sinkhorn`, `coding-discrete-information-geometry`
- **Verification:** Pure-stdlib zero-float exact-$\mathbb{Q}$ verifier (`src/verify_permutohedron_hall.py`, SHA-256 `836562a1b35a2a88`, ALL PASS) + zero-dependency Lean 4.36.0 (`lean/PermutohedronHallSharp.lean`, `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).

---

## Summary of Main Results

In `arXiv:2611.34537v1`, Rossi studies Hall's matching condition between adjacent levels $(j, j+1)$ of the poset $\mathrm{OP}_n$ of ordered set partitions of $[n]$ (the face lattice of the permutohedron, level sizes $N_j = j!\,S(n,j)$ with mode near $n/(2\ln 2) \approx 0.7213475\,n$). Rossi's Theorem 1.1 proves Hall's condition outside the asymptotic window $(28/39\,n,\ 13/18\,n)$ of width $n/234 \approx 4.2735 \times 10^{-3}\,n$, reports uncertified floating-point LP limits ($75/104$ for Case (a) and $\approx 0.72135$ for Case (b)), and poses Open Questions 1–2 (closing/explaining the window and characterizing when the normalized matching property fails).

We establish three sharp, fully certified results:

### Theorem 1 — Exact 21.33x–21.65x Compression of Rossi's Theorem 1.1 Window

1. **Theorem 1(a) (Exact Optimal $S_0 = 6$ Lower Bound — 17.55x tighter gap to mode):**
   Define the integer-scaled block potential (scale $208$):
   $$\Omega(1) = 0,\ \Omega(2) = 116,\ \Omega(3) = 246,\ \Omega(4) = 392,\ \Omega(5) = 570,\qquad \Omega(s) = 150(s - 1)\ \ (s \ge 6),$$
   with symmetric integer split weights $w(i, s-i)$ summing to $\Omega(s)$:
   - $s=2$: $w(1,1)=116$;
   - $s=3$: $w(1,2)=w(2,1)=123$;
   - $s=4$: $w(1,3)=w(3,1)=124,\ w(2,2)=144$;
   - $s=5$: $w(1,4)=w(4,1)=145,\ w(2,3)=w(3,2)=140$;
   - $s=6$: $w(1,5)=w(5,1)=240,\ w(2,4)=w(4,2)=120,\ w(3,3)=30$;
   - **$s \ge 7$ (universal 1-line tail):** $w(2, s-2) = w(s-2, 2) = 75(s-1)$ and all other $w(i, s-i) = 0$.

   Then for **every** $x, y \ge 1$:
   - $\Omega(x+y) \ge \Omega(x) + \Omega(y)$ (universal superadditivity),
   - $\kappa(x,y) := w(x,y)/\binom{x+y}{x} \le \frac{\Omega(x)+\Omega(y)}{2} + 208 - 75(x+y)$ (using $d(x) := \Omega(x) - 150x \ge -208$, attained uniquely at $x=4$, and $150/s < 26 \le \mathrm{RHS}(2, s-2)$ for all $s \ge 7$),
   - boundary term $h(s) = 75s - \frac{1}{2}\Omega(s) = -\frac{1}{2}d(s) \le 104$.

   Consequently, whenever
   $$104\,j \le 75\,n - 104,$$
   $G_j$ has a matching saturating level $j$. The distance to the mode drops from $1/(2\ln 2) - 28/39 = 3.399 \times 10^{-3}$ to $1/(2\ln 2) - 75/104 = 1.937 \times 10^{-4}$ (**17.55x tighter**).

2. **Theorem 1(b) (Clean $S=8$ & Ultra-Sharp $S=10$ Upper Bounds — 131.6x–236.6x tighter gap to mode):**
   - **Clean $S=8$ rule (denominator $384$, integer table $768 K(x,y)$):**
     $$384\,j \ge 277\,n + 107 \implies G_j \text{ has a matching saturating level } j+1.$$
     All pair inequalities hold for all $x, y \ge 1$, exact Condition (i) $Y(b_{p,i}) - Y(a) \ge 0$ holds with strict positive minimum margin $12/768 = 1/64$, and $g(s) = \frac{277}{768}s - \frac{1}{2}\bar u(s) \ge \frac{277}{768}$.
     Together with Theorem 1(a), the proved window width collapses to
     $$\frac{277}{384} - \frac{75}{104} = \frac{1}{4992} \approx 2.003 \times 10^{-4} \qquad \left(\text{exact }\frac{64}{3} = \mathbf{21.33\times}\text{ narrower than Rossi's }\frac{1}{234}\right).$$
     For $n=100$, the remaining window shrinks from $\{71, 72\}$ to $\{72\}$; for $n=1000$, it shrinks from 5 levels $\{718, 719, 720, 721, 722\}$ to **a single level $\{721\}$** out of $999$.
   - **Ultra-sharp $S=10$ rule (denominator $119211$):**
     $$119211\,j \ge 85993\,n + 33218 \implies G_j \text{ has a matching saturating level } j+1,$$
     achieving gap $3.70 \times 10^{-6}$ to the mode (**236.6x tighter** than Rossi's $13/18$) and combined window width $\frac{2447}{12397944} \approx 1.974 \times 10^{-4}$ (**21.65x narrower**).

---

### Theorem 2 — Unconditional Infinite-Support Dual Barriers (Explaining Rossi Section 4)

1. **Theorem 2(a) (Exact 5-Pair Farkas Ceiling $\lambda \le 75/104$ for ALL Supports $S \le \infty$):**
   Let $\kappa(x,y) = \kappa(y,x) \ge 0$ be **any** weight function (of arbitrary, possibly infinite support, without assuming superadditivity or linear tails) satisfying Rossi's Case (a) pair inequality $\kappa(x,y) \le \frac{\Omega(x)+\Omega(y)}{2} + 1 - \frac{\lambda}{2}(x+y)$ with $\Omega(1) = 0$ and $\Omega(s) = \sum_{i=1}^{s-1}\binom{s}{i}\kappa(i,s-i)$. Combining the five inequalities at $\{(1,1),(1,2),(1,3),(2,2),(4,4)\}$ with Farkas dual multipliers $(36, 24, 8, 6, 1)$ gives:
   $$\Omega(2) \le 2 - 2\lambda,\quad \Omega(3) \le 12 - 15\lambda,\quad \Omega(4) \le 74 - 100\lambda,$$
   $$0 \le \kappa(4,4) \le \Omega(4) + 1 - 4\lambda \le 75 - 104\lambda \implies \lambda \le \frac{75}{104}.$$
   Thus Rossi's empirical LP wall at $75/104$ (checked up to $S=16$) is an **unconditional infinite-support theorem**, and Theorem 1(a) already attains it at $S_0 = 6$.

2. **Theorem 2(b) (Exact Case (b) Thresholds & `(8,8)` Re-Ignition Blowup):**
   Because the Case (b) lower-bound operator $T_\lambda(u)_s = \sum_{i=1}^{s-1}\binom{s}{i}\max\!\big(0, \frac{u_i+u_{s-i}}{2} + 1 - \frac{\lambda}{2}s\big)$ is monotone non-decreasing in $u$, every valid Case (b) rule satisfies $\bar u(s) \ge \bar u_{\min}^{(\lambda)}(s)$ for all $s \ge 1$.
   - For minimal rules, exact Condition (i) fails precisely at the rational root of $2K(3,5) - K(3,8) = 0$:
     $$\lambda_b^{\mathrm{cond\,(i)}} = \frac{51485}{71373} \approx 0.72135121124.$$
   - Independently of Condition (i), at the exact `(8,8)` re-ignition root $\lambda_{8,8} = \frac{515945}{715248} \approx 0.72135119567$, $\bar u_{\min}(8) + 1 - 8\lambda$ turns positive, re-igniting $\bar u_{\min}(16) > 0$ even after four consecutive zeros $\bar u_{\min}(12)=\dots=\bar u_{\min}(15)=0$; at $\lambda = 721351194/10^9$, $\bar u_{\min}(s)$ explodes super-exponentially ($\bar u_{\min}(16) > 15$, $\bar u_{\min}(23) > 5.3 \times 10^{10}$), sending $g(s) = \frac{\lambda}{2}s - \frac{1}{2}\bar u(s) \to -\infty$ and unconditionally ruling out every bounded-$g$ / finite-support Case (b) rule of any support $S \le \infty$.

---

### Theorem 3 — Universal Failure of the Normalized Matching Property for Every Fixed $j \ge 2$ (Open Question #2)

1. **Analytic Proof for All Fixed $j \ge 2$:**
   By strict convexity of $s \mapsto 2^s - 2$, the balanced composition ($n = qj + r$, $0 \le r < j$) attains the minimum out-degree $d_{\min}(n,j) = (j+r)2^q - 2j < 2j \cdot 2^{n/j}$. By the Bonferroni lower bound $N_{j+1} \ge (j+1)^n - (j+1)j^n$ and $N_j \le j^n$,
   $$\frac{N_{j+1}}{N_j} \ge \left(1 + \frac{1}{j}\right)^n - (j+1).$$
   Since $(j+1)^j > 2 j^j$ for **every** $j \ge 2$ (proved constructively in Lean via $(j+1)^k \ge j^k + k j^{k-1} + j^{k-2}$), we have $1 + 1/j > 2^{1/j}$, so the singleton $S = \{a_{\min}\}$ violates the normalized matching property $|\partial S|/N_{j+1} \ge |S|/N_j$ for **every** fixed $j \ge 2$ and all sufficiently large $n$.

2. **Exact Finite Witnesses Matching Rossi's Empirical Table:**
   - Exact singleton first-failure thresholds ($j = 2..7$): $n_0(2)=12$, $n_0(3)=21$, $n_0(4)=28$, $n_0(5)=38$, $n_0(6)=48$, $n_0(7)=58$ (matching Rossi's exact $j=2 \to 12$ and $j=4 \to 28$ directly!).
   - Exact resolution of Rossi's $(n=20, j=3)$ failure via the balanced-orbit family $S = \{a \in L_3 : \max_p s_p \le 7\}$: $|S| = 399{,}072{,}960$, $|\partial S| = 123{,}446{,}568{,}960$, with $|\partial S| \cdot N_3 < |S| \cdot N_4$ ($0.113716 < 0.114556$).
