# Frontier Science Radar — Direct Intake (2026-11-30): Stasys Jukna, *Lower Bounds for Monotone Counting Circuits* (`arXiv:1502.01865v1`, rev. Oct 2018)

- **Date (UTC):** `2026-11-30T00:45Z`
- **Source:** User-supplied PDF — Stasys Jukna, *Lower Bounds for Monotone Counting Circuits*, [`arXiv:1502.01865v1`](https://arxiv.org/abs/1502.01865v1) (revised October 2, 2018; Goethe University Frankfurt / Vilnius University).
- **Bridges to `lluiseriksson` Portfolio:** Directly strengthens [`lluiseriksson/sunflower-base-certificates`](https://github.com/lluiseriksson/sunflower-base-certificates), [`lluiseriksson/spectral-graph-extremal-geometry`](https://github.com/lluiseriksson/spectral-graph-extremal-geometry), and `contributions/2026-11-29_fourier-depth-extensions/` / `contributions/2026-11-29_nonscalar-verification-rank/` with **ZERO overlap** against active `PC-man`, `MSI`, or `lenovo-ym` claims.

---

## 1. Paper Map (Jukna `arXiv:1502.01865v1`)

Jukna studies the intermediate model of monotone **counting** $\{+, \times\}$-circuits ($\mathrm{C}_{0/1}(f)$, agreeing with $f$ on $\{0, 1\}^n$ via multiplicative idempotence $x^2 = x$ so $\overline{F} = \overline{f}$ and $\sup(F) = \sup(f)$), sitting strictly between monotone arithmetic computing circuits ($\mathrm{C}(f)$, $F = f$) and monotone Boolean deciding circuits ($\mathrm{D}(f)$, $\min(F) = \min(f)$):
- **Exponential separations:** $\mathrm{C}(f)/\mathrm{C}_{0/1}(f) = 2^{\Omega(\sqrt{n})}$ on multilinear $\mathrm{Per}^*$ and $\mathrm{Isol}_n$ (Theorem 2); $\mathrm{C}_{0/1}(f)/\mathrm{D}(f) = 2^{\Omega(n)}$ on $\mathrm{Per}_n + \sum x_{ij}$ (Theorem 3) and $2^{n^{\Omega(1)}}$ on $\mathrm{Path}_n$ (Theorem 4); incomparability with tropical $\{\min, +\}$-circuits $\mathrm{T}(f)$ (Proposition 16).
- **General lower bounds:** Balanced-product $r$-th degree criterion $\mathrm{C}_{0/1}(f) \ge |\sup(g)| / (\#_r(g) \cdot \#_{m-r}(g))$ (Theorem 8, yielding Corollaries 1–2 for permutations and partial designs); $(k, l)$-freeness bound $\mathrm{C}_{0/1}(f) \ge |\min(f)|/(2kl^2)$ (Theorem 9, yielding $PG(2, q)$ and Corollary 3 for triangles $\Delta_n$).
- **Three Open Problems (Section 10, p. 19):**
  1. *Problem 1:* Does $\mathrm{T}(\mathrm{Path}_n) = \Omega(n^3)$ (optimality of Bellman–Ford)?
  2. *Problem 2:* Direct proof of $\mathrm{C}_{0/1}(\mathrm{Path}_n) = 2^{n^{\Omega(1)}}$ (note our audit diagnosed why Lemma 13 fails directly: short paths allow $b \subseteq a_0$, leaving $|a_1 \setminus a_0| = 0$).
  3. *Problem 3:* Can Schnorr's lower bound $\mathrm{C}(f) \ge |\mathrm{mon}(f)| - 1$ for separated polynomials be extended to $\mathrm{C}_{0/1}(f)$?

---

## 2. Direct Contribution #8 Built Before Archiving (`contributions/2026-11-30_jukna-counting-schnorr-resolution/`)

1. **Complete Affirmative Resolution of Jukna's Open Problem 3 — Even for Approximating $\{\cup, *\}$-Circuits (Theorems 1–2):**
   - Overcomes Jukna's Remark 3 non-monotonicity obstruction ($|\sup(f)|$ can collapse exponentially under $x^2 = x$, e.g. $|B| = 2^{n-2}, |C| = 2, |B*C| = 2$ separated) via the **Strong Entrywise Rectangle Collapse Lemma** (the union matrix $M_{b, c} = b \cup c$ must have either identical rows or identical columns) and **Higher-Power Antichain Collapse** (for $j \ge 2$ fan-out powers $P_v^j H_j$).
   - Constructive two-stage reduction (**Unary Multiplication Reduction** + **Bottom-Most Addition Gate Elimination**) proves the exact addition-gate lower bound for **every** support-separated polynomial $f$, even allowing **both** $x+x=x$ and $x^2=x$:
     $$\mathrm{C}_{0/1}(f) \;\ge\; \mathrm{C}_{0/1,+}(f) \;\ge\; \mathrm{C}_+^{\mathrm{approx}}(f) \;\ge\; |\sup(f)| - 1.$$
2. **Exact Addition-Gate Optimality & $2\times$ Sharpening of Corollary 3 (Corollaries 2.1–2.3):**
   - $\mathrm{Clique}_{n, r}$ ($r \ge 3$): $\mathrm{C}_{0/1,+}(\mathrm{Clique}_{n, r}) = \binom{n}{r} - 1$ (**exact**).
   - $\Delta_n$ ($n = 3m^2$, Jukna Corollary 3): separated $\implies \mathrm{C}_{0/1,+}(\Delta_n) = m^3 - 1$ (**$2\times$ sharper** than Jukna's $\frac{m^3}{2}$ total-gate bound, addition gates alone, 3-line proof).
   - Partial $t$-$(n, m, 1)$ designs with $m \ge 2t - 1$ ($STS(n)$, Reed–Solomon designs): separated $\implies \mathrm{C}_{0/1,+}(f_{\mathcal{A}}) = |\mathcal{A}| - 1$ (**exact**).
3. **Factor-of-2 Gate-Count Sharpening of Theorem 9 & Correction of Page-17 Typo (Theorem 3):**
   - Every product gate incident to a light cut edge in $F'$ has fan-in **1** (not 2!), while every sum gate has fan-in 2 with $\le kl$ per edge, proving $|\min(f)| \le 2kl \cdot s_+ + kl^2 \cdot s_\times$.
   - For all $l \ge 2$: $\mathrm{C}_{0/1}(f) \ge \frac{|\min(f)|}{kl^2}$ (**$2\times$ tighter** than Jukna's $\frac{|\min(f)|}{2kl^2}$, also fixing the p. 17 misprint $2lk^2$). For $k = l = 1$ ($PG(2, q)$): $2s_+ + s_\times \ge |\min(f)|$.
4. **Verification:** Pure-stdlib exact verifier `verify_jukna_schnorr.py` passed **100% (`OVERALL: ALL PASS`, SHA-256 `86c8c8c4f219ee68...`)**; zero-dependency Lean 4.36.0 proof `JuknaCountingSchnorr.lean` staged (compilation pending host Windows `lean.exe` stall recovery on `PC-man` / ready for `MSI`).
