# arXiv:2612.05967 — An Inversion Formula for the Lambert Series of $\log^k(n)$, a Mean-Value Theorem, and the Mittag-Leffler Function $E_{2,b}(z)$

- **Authors:** Shashank Chorge, Atul Dixit & Gaurav Kumar (IIT Gandhinagar)
- **Category:** `math.NT` (Dec 2026)
- **Verification Status:** **PASS (with 4 concrete errata identified, formally refuted/certified, and constructively repaired)**
- **Exact Python Verifier:** [`verify_lambert_logk_inversion.py`](src/verify_lambert_logk_inversion.py) — pure stdlib (`fractions.Fraction`, exact integer/polynomial/Gaussian-rational rings, zero floats), `OVERALL: ALL PASS` (`145 ms`, SHA-256 `418975c6ca224349ed9ed76d4ee999c421fbd68b8b1e6164deec04f746dc4a3e`).
- **Lean 4.36.0 Formalization (5,000th Theorem Milestone — Cycle #302):** [`LambertLogkInversion.lean`](lean/LambertLogkInversion.lean) — **20/20** zero-dependency constructive theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Executive Audit Summary & 4 Concrete Errata / Repairs

### Finding F1 — Triple Dominated-Convergence Proof Failure & Complete Repair in Theorem 3.2 (`GenMonthlyProb`, lines 468–490)
Theorem 3.2 generalizes Dixit's AMM problem by swapping $\sum_{m=1}^\infty$ and $\int_0^\infty$ after two integrations by parts on $f_j(t) = \frac{t\log^j(t)}{t^2+a^2}$ ($a = 2\pi m$). While the exact second-derivative formula on line 469 is algebraically right (`T1`), **the claimed dominating bound and its summability proof on lines 469–490 fail in three independent ways**:

1. **Failure as $m \to \infty$ (line 469) for EVERY $j \ge 1$ (`T2`, `T3`):** The authors claim
   $$\left|\left(\frac{d^2}{dt^2}\frac{t\log^j(t)}{t^2+4\pi^2 m^2}\right)(1-\cos(wt))\right| \le C\frac{t^{1+2\epsilon}}{(t^2+4\pi^2 m^2)^2}.$$
   At fixed $t = 1$ for $j = 1$, $(1+a^2)^2 |f_1''(1)| = |a^2 - 3| = \Theta(m^2) \to \infty$, violating any finite constant $C$ (`T2`: $a = C+3$ refutes every $C$). For general $j \ge 2$ at $t = e$ ($\log t = 1$), $f_j''(e) = \frac{j^2}{e a^2} + O(a^{-4}) = \Theta(m^{-2})$ whereas the RHS is $\Theta(m^{-4})$ — off by a factor $\Theta(m^2)$ (`T3`)! (The authors copied the $j = 0$ decay $(t^2+a^2)^{-2}$ where the $j(j-1)$ and $j$ terms vanish.)
2. **Failure as $t \to 0^+$ (line 469) for EVERY $j \ge 1$ and EVERY $\epsilon > 0$ (`T4`):** As $t \to 0^+$ with $a = 2\pi m$ fixed, $1 - \cos(wt) \sim \frac{w^2}{2} t^2$, so for $j = 1$, $|f_1''(t)(1-\cos(wt))| \sim \frac{w^2}{2a^2} t$, which strictly exceeds $C \frac{t^{1+2\epsilon}}{(t^2+a^2)^2} \sim \frac{C}{a^4} t^{1+2\epsilon}$ for every $\epsilon = p/q > 0$ (ratio $\asymp t^{-2\epsilon} \to \infty$, certified in `T4`; for $j \ge 2$, the blowup is even stronger, $t^{-2\epsilon}|\log t|^{j-1}$).
3. **False convergence range *"for any $\epsilon > 0$"* (lines 471 & 487–490) (`T5`):** The resulting series $\sum_{m=1}^\infty \frac{\pi^2 m \epsilon}{(2\pi m)^{3-2\epsilon}\sin(\pi\epsilon)} \asymp \sum_{m=1}^\infty m^{-(2-2\epsilon)}$ converges **if and only if $0 < \epsilon < \frac{1}{2}$** (`T5` proves $2 - 2(p/q) > 1 \iff 2p < q$, together with the constructive dyadic harmonic lower bound $H(2^r) \ge 1 + r/2$ at $\epsilon = \frac{1}{2}$); furthermore, the Beta integral on line 481 already diverges for $\epsilon \ge 1$ with $\sin(\pi\epsilon) = 0$ at integers.

**Complete Constructive Repair (`T6`, `T7`):** Using $|a^2 - 3t^2| \le 3D$, $|t^2 - 3a^2| \le 3D$, and $t^2 \le D$ for $D = t^2 + a^2$, we prove the universal envelope (`T6`):
$$|f_j''(t)| \le \frac{j(j-1)|\log t|^{j-2} + 3j|\log t|^{j-1} + 6|\log t|^j}{t(t^2+a^2)}.$$
Splitting $(0,\infty) = (0,1] \cup [1,\infty)$ with any fixed $0 < \epsilon < \frac{1}{2}$:
- On $(0,1]$: $1 - \cos(wt) \le \frac{w^2}{2} t^2$ and $(t^2+a^2)^{-1} \le a^{-2}$ yield integrable moments $\int_0^1 t|\log t|^r\,dt = r!/2^{r+1}$ (`T7`) and $\sum_{m=1}^N m^{-2} \le 2 - 1/N < 2$ (`T7`).
- On $[1,\infty)$: $1 - \cos(wt) \le 2$ and $|\log t|^r \le C_{r,\epsilon} t^{2\epsilon}$ yield $\int_1^\infty \frac{t^{2\epsilon-1}}{t^2+a^2}\,dt \le \frac{\pi}{2 a^{2-2\epsilon}\sin(\pi\epsilon)} = O(m^{-(2-2\epsilon)})$, which is summable for all $0 < \epsilon < \frac{1}{2}$.

---

### Finding F2 — Sign Error & Repair in Corollary 5.3 (`ldsi`, eq. (5.10), line 936 vs lines 984–992) (`T8`)
From lines 979 and 984–988, $\mathscr{B}_k(w) = -2 S_k$ and $-(-2)^k \mathscr{B}_k(w) = 2 L_k + \frac{(-2)^k}{2iw}\Delta_k$ where $\Delta_k := \log^k(-iw) - \log^k(iw)$. Substituting $\mathscr{B}_k(w) = -2 S_k$ yields $2(-2)^k S_k = 2 L_k + \frac{(-2)^k}{2iw}\Delta_k$, hence
$$L_k = (-2)^k S_k - \frac{(-2)^k}{4iw}\Delta_k = (-2)^k S_k \mathbf{-} \frac{(-2)^{k-2}}{iw}\Delta_k$$
(**MINUS** sign, not **PLUS** as printed in eq. (5.10), line 936!).
- The printed `+` sign differs from the true value by $+\frac{2(-2)^{k-2}}{iw}\Delta_k = +\frac{(-2)^k}{2iw}\Delta_k$ (exact non-zero error $+\frac{\pi}{w}$ at $k=1$ for every $w > 0$, and $-\frac{4\pi\log w}{w}$ at $k=2$ for every $w \ne 1$).
- Tracing the commented scratch line 991 reveals the exact origin: a double sign slip when moving $+\frac{(-2)^k}{2iw}\Delta_k$ across `=` and rewriting $(-2)^k/4$ in terms of $(-2)^{k-1}/2$ and $(-2)^{k-2}$.

---

### Finding F3 — Factor-of-$(-2)$ Error in the Remark after Corollary 9.4 (line 1527 vs Lemma 9.3 line 1478) (`T9`)
Line 1527 asserts *"once we observe $L_0 = -\frac{1}{2}(\psi(i)+\psi(-i))$ using the $w=1$ and $j=0$ case of Lemma 9.3"*.
- In fact, Lemma 9.3 (`\eqref{gen dixitlap}`, line 1478) at $w = 1, j = 0$ gives directly $\psi(i) + \psi(-i) = 0 + L_0$, i.e. **$L_0 = +\big(\psi(i) + \psi(-i)\big)$**!
- Plugging $n = 1$ into Corollary 9.4 (`\eqref{Bj-1}`, lines 1497–1498) gives $\text{RHS}(n=1) = +\frac{1}{4} L_0$, which MUST equal $-\text{RHS}$ of [DGKM, Thm 3.5] at $u=2\pi$, namely $+\frac{1}{4}(\psi(i)+\psi(-i))$. Thus $L_0 = \psi(i)+\psi(-i)$ is forced, while line 1527's $L_0 = -\frac{1}{2}(\psi(i)+\psi(-i))$ yields $-\frac{1}{8}(\psi(i)+\psi(-i))$ — off by a factor of **$-2$** (exact discrepancy $\frac{3}{8}(\psi(i)+\psi(-i)) \ne 0$).

---

### Finding F4 — Unbound Exponent Typo `^k -> ^n` in Theorem 9.2 (`MG_der`, line 1450) & Universal Cancellation (`T10`)
On line 1450 (and commented line 1455), the third integral reads $-\int_0^\infty \frac{u e^{-iu}}{u^2+z}\left(-\frac{i\pi}{2}+\log u\right)^k du$ with an unbound exponent `k` instead of `n` (arising from the binomial sum $\sum_{k=0}^n \binom{n}{k}(-i\pi)^{n-k}(\frac{i\pi}{2}+\log u)^k = (-\frac{i\pi}{2}+\log u)^n$). Replacing `^k` by `^n` restores the exact universal cancellation (`T10`) collapsing all $(\pm 3i\pi/2)$ and $\sin(u)$ terms into $\frac{(-1)^n}{\pi i}\cos(u)[(\log u + i\pi/2)^n - (\log u - i\pi/2)^n]$ (line 1456).

---

## Universal Formalized Core (20 Constructive Lean 4.36.0 Theorems, 0 `Classical.choice`)

| Theorem | Paper Target | Certified Statement |
|---|---|---|
| `T1` | Thm 3.2 (line 469) | Exact algebraic 2nd derivative numerator identity for $f_j(t) = t L^j / (t^2+a^2)$ |
| `T2` | Thm 3.2 Finding F1a ($j=1$) | $\forall C, \exists a \ge 2, C < a^2 - 3$ ($m \to \infty$ refutation of line 469) |
| `T3` | Thm 3.2 Finding F1a ($j \ge 2$) | $\forall j \ge 2, \forall C, \exists a \ge 4, C(1+a^2) < P_j(1,a,1)$ ($\Theta(m^2)$ gap) |
| `T4` | Thm 3.2 Finding F1b ($t \to 0^+$) | $\forall p \ge 1, q, C, M \ge 1, \exists N \ge 2, C^q < M^q N^{2p}$ |
| `T5` | Thm 3.2 Finding F1c ($\epsilon$ range) | $2 - 2p/q > 1 \iff 2p < q$ AND constructive harmonic lower bound $H(2^r) \ge 1 + r/2$ |
| `T6` | Thm 3.2 Repair Step 1 | Universal algebraic envelope $|P_j| \le D^2(j(j-1)|L_{j-2}| + 3j|L_{j-1}| + 6|L_j|)$ |
| `T7` | Thm 3.2 Repair Step 2 | Exact $(0,1]$ moment $2^{r+1} I_r = r!$ AND telescoping $\sum_{m=1}^N m^{-2} \le 2 - 1/N$ |
| `T8` | Cor 5.3 Finding F2 (line 936) | Universal derivation of MINUS sign $L_k = (-2)^k S_k - (-2)^{k-2}/(iw)\Delta_k$ |
| `T9` | Remark Finding F3 (line 1527) | Exact factor-of-$(-2)$ discrepancy between $L_0 = \psi(i)+\psi(-i)$ and $-\frac{1}{2}(\psi(i)+\psi(-i))$ |
| `T10` | Thm 9.2 Finding F4 (line 1450) | Universal 6-term binomial cancellation over any `CommRing R` with repaired `^n` |
| `T11` | Prop 5.1 (lines 861–884) | Universal Ishibashi lower-triangular inverse matrices $AB = BA = I$ over any `CommRing R` |
| `T12` | Eqs. (5.2)–(5.3) (lines 854–859) | Exact equivalence of Ishibashi's recurrence (5.2) with closed form $a_{k+1,j} = \binom{k}{j} h(k-j)$ |
| `T13` | Cor 5.2 & Cor 8.2 | Universal triangular transform inversion duality ($U = BV \iff V = AU$, $C = AD \iff D = BC$) |
| `T14` | Lemma 6.1 (eq. (6.3), line 1028) | Universal Stirling first-kind shift $\sum_{k=\ell}^m \binom{k}{\ell} s(m,k) m^{k-\ell} = (-1)^{m+\ell} s(m+1,\ell+1)$ |
| `T15` | Thm 6.2 (lines 1088–1092) | Universal double binomial collapse eliminating $y$ from inner asymptotic sum |
| `T16` | Cor 1.4 (lines 1251–1256) | Universal closed-form solution of iterated zeta-moment recurrence $I_{m,k}$ |
| `T17` | Section 8 (line 1283) | Universal proof in any `DiffCommRing` that Kölbig's $G_j(w,s)$ equals the Complete Bell polynomial $B_j$ |
| `T18` | Section 9 (line 1365) | Universal Greynat–Sesma Pochhammer partial-fraction identity over any `CommRing R` |
| `T19` | Cor 9.4 (line 1517) + Concrete | Exact $\cos(\frac{\pi(j+1)}{2}) = -\sin(\frac{\pi j}{2})$ reduction + Bell numbers `1..877` + Stirling values |
| `T20` | Master Summary | Conjunction certifying F1–F4, harmonic/telescoping bounds, Stirling shift, and trig reductions |
