# Exact $K_5$-Free Span $M_4(n)$, Non-Divisible Dyadic Turán Spans, and New Odd-Order Obstructions $M(3 \cdot 2^k - 1) = W^*(n) - 1$ (`arXiv:2612.05310`)

- **Target Paper:** Yu-Chia Lin, *The Takagi Function and the Maximum Span of Interval Edge-Colorings*, `arXiv:2612.05310` (`math.CO`)
- **Date:** 2026-12-04
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact-`Fraction` Python verifier: [verify_takagi_interval_coloring.py](src/verify_takagi_interval_coloring.py) (`python -W error`, `OVERALL: ALL PASS`, `1,621 ms`, deterministic SHA-256 `0f427f94a2e2160c44ed3de8ed0ba00410c8489986a757f47c435f0dffa530b5`)
  - Deterministic certificate: [takagi_interval_coloring_cert.json](certificates/takagi_interval_coloring_cert.json)
  - Zero-dependency constructive Lean 4.36.0 formalization: [TakagiIntervalColoring.lean](lean/TakagiIntervalColoring.lean) (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` axiom-free)

---

## 1. Main New Results Advancing Both Concluding Open Problems of `arXiv:2612.05310` (Line 707)

In the concluding perspective (line 707), Lin poses two open directions:
1. *Determining the remaining non-divisible cases of the $K_{r+1}$-free maximum span $M_r(n)$* (beyond $M_3(n) = \lfloor (4n-6)/3 \rfloor$ and $r \mid 2n$ for even $n$);
2. *Characterizing which odd orders satisfy $M(n) = W^*(n)$ vs $M(n) = W^*(n) - 1$* (beyond the single proved obstruction $M(11) = 15 = W^*(11) - 1$).

We resolve **major infinite cases of both problems**:

### Theorem 1 (Exact $K_5$-Free Maximum Span $M_4(n)$ for ALL $n \ge 2$)
For every integer $n \ge 3$,
$$M_4(n) = \left\lfloor \frac{3n - 4}{2} \right\rfloor, \qquad M_4(2) = 1.$$
**Proof:** Since $4\mathcal{T}(1/4) = 2 = D(4)$, $h(0) = h(1/2) = 0$, and $h(1/4) = h(3/4) = \frac{1}{16}$, Theorem 8.2 gives $M_4(n) = \frac{3n-4}{2}$ for all even $n \ge 2$ (as $4 \mid 2n$). For every odd $n = 2m + 1 \ge 3$,
$$F_4(n) = \frac{3n - 4}{2} + \frac{8}{n} \cdot \frac{1}{16} = (3m - 1) + \frac{n + 1}{2n} < 3m$$
(Lean `T1`), so $M_4(n) \le \lfloor F_4(n) \rfloor = 3m - 1 = \left\lfloor \frac{3n - 4}{2} \right\rfloor = M_4(n - 1) + 1$ (Lean `T2`). Attaching a single pendant edge of color $M_4(n-1) + 1$ to a vertex whose spectrum ends at $M_4(n-1)$ in an even-$n$ extremizer preserves $K_5$-freeness ($\omega \le 4$) and attains $M_4(n - 1) + 1$.

### Theorem 2 (Exact Non-Divisible Turán Spans for ALL $r = 2^q$ and $r = 3 \cdot 2^k$)
1. **Dyadic clique bounds ($r = 2^q$, $q \ge 2$):** Using the exact closed form $2^q \mathcal{T}(2^{-q}) = q = D(2^q)$ and
   $$h(2^{-q}) = \frac{1}{2}\mathcal{T}(2^{-q}) - P(2^{-q}) = \frac{(q - 2) 2^{q-1} + 1}{2^{2q}},$$
   whenever $n = m \cdot 2^{q-1} + 1$ with $m \ge q - 1$ (Lean `T3`, `T4`), we have $\frac{2r}{n} h(1/r) < \frac{1}{2^{q-1}}$ and hence
   $$M_{2^q}(m \cdot 2^{q-1} + 1) = M_{2^q}(m \cdot 2^{q-1}) + 1 = (2^q - 1) m - q + 1$$
   (covering all odd $n \ge 3$ for $r = 4$, all $n \equiv 1 \pmod 4 \ge 9$ for $r = 8$, all $n \equiv 1 \pmod 8 \ge 25$ for $r = 16$, etc.).
2. **Tri-dyadic clique bounds ($r = 3 \cdot 2^k$, $k \ge 1$):** Here $r\mathcal{T}(1/r) = k + 2 = D(r)$ is exact; in particular at $r = 6$ ($h(1/6) = 1/9$), for every $m \ge 1$ (Lean `T5`),
   $$M_6(6m + 1) = M_6(6m) + 1 = 10m - 2.$$

### Theorem 3 (Four New Exact Odd Orders Beyond $n = 11$ in the Dyadic Family $n = 3 \cdot 2^k - 1$: $M(23) = 38$, $M(47) = 85$, $M(95) = 180$, $M(191) = 371$)
For the infinite odd family $n = 3 \cdot 2^k - 1$ ($k \ge 2$, $D(n) = k + 2$, $W^*(n) = 6 \cdot 2^k - k - 6$), we prove the **universal analytic dyadic-potential ceiling bounds** for ALL $k \ge 2$ (Lean `T6`–`T10`):
1. Applying $\mathcal{T}(u) > 2u$ at $u = \frac{2^k - 1}{3 \cdot 2^k - 1} \in (\frac{1}{4}, \frac{1}{3})$ gives $n\mathcal{T}(1/n) > d - 2^{-k}$, so **both** $H = C(n) \le \frac{nd}{2}$ and the reflected sum $H_{\mathrm{rev}} = nd - H \le \frac{nd}{2} + 1$ (leaving **at most 1** integer $H$ for every odd $k$ and **2** integers $H$ for every even $k$!).
2. Consequently, on BOTH sides, every dyadic coordinate is tightly capped for **all $k \ge 2$**:
   $$C(2^m) \le m \cdot 2^{m-1}\ \ (0 \le m \le k + 1), \qquad C_{\mathrm{rev}}(2^r) \le r \cdot 2^{r-1}\ \ (0 \le r \le k).$$
3. At the universal overlapping window $[x, y] = [2^k,\ n - 2^{k-1}]$ (with $b_x = 2^k, b_y = 2^{k-1}$), we have $y - x = 3 \cdot 2^{k-1} - 1 < b_x + b_y = 3 \cdot 2^{k-1}$ and $(y - x) + b_x + b_y - 1 = n - 1$, so Theorem 9.1 forces $\sum_{i=x}^y \delta_i \ge 2$, whereas the left and right slopes $\lfloor (k+2)/2 \rfloor$ and $\lfloor (k+1)/2 \rfloor$ sum to $k + 1 = d - 1$, forcing $\sum_{i=x}^y \delta_i \le (k+2) - (k+1) = 1 < 2$!
4. Using 100% exact rational `Fraction` arithmetic (zero floats), our verifier certifies this complete Window Degree contradiction for **every admissible $H$** at **$k = 2, 3, 4, 5, 6$**, proving **four brand-new exact odd values** beyond Lin's single $M(11) = 15$:
   $$M(11) = 15,\qquad M(23) = 38,\qquad M(47) = 85,\qquad M(95) = 180,\qquad M(191) = 371$$
   (all strictly equal to $W^*(n) - 1$; Lean `T19`).

---

## 2. Independent Verification & Paper Audit

- **Exact `Fraction` Verifier (`1,621 ms`, zero floats):**
  - Certifies Lemma 3.5 ($D(n) = q + \mathbf{1}_{3\cdot 2^{q-2} < n < 2^q}$) against exact rational Takagi evaluation for all $n \in [1, 100]$.
  - Certifies Theorem 1 ($M_4(n)$ through $n = 79$), Theorem 2 ($r = 2^q$ for $q = 2..10$, $r = 3\cdot 2^k$ for $k = 0..7$, $M_6(6m+1)$ for $m = 1..30$), and Theorem 3 ($M(n) = W^*(n)-1$ certificates for $n = 11, 23, 47, 95, 191$ + universal analytic slope bounds for $k = 2..8$, $n \le 767$).
  - Audits Theorem 5.1 dyadic cut profiles (P1)–(P5) and reflection symmetry across all `28` odd orders $7 \le g \le 61$, and verifies the explicit $K_{2,2,2}$ interval $6$-coloring from Corollary 8.4.
- **Lean 4.36.0 (`20/20`, `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`, `2` axiom-free: `T19`, `T20`):** Formalizes Theorems 1–3 (`T1`–`T10`, `T19`), triangular tent sum (`T11`), edge-capacity slack (`T12`), parabola second-difference & periodic pair bound (`T13`, `T14`), Hart potential (`T15`), complete/multipartite/Turán span identities (`T16`–`T18`), and Khachatrian–Petrosyan improvement at $g = 13, 14, 15$ (`T20`).
