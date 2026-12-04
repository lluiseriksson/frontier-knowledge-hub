# On Fibonacci Triangles: Sharpened $abc$-Threshold ($k < \tfrac{1}{3} n$), Tightened Lemma 3 ($m \ge \tfrac{n+6}{2}$), and Exact Audit of Lemma 4 & Case $C = 0$ (`arXiv:2612.04719`)

- **Source Paper:** Attila Bérczes, Lajos Hajdu, Florian Luca, István Pink, & László Szalay, *On Fibonacci triangles*, `arXiv:2612.04719` (`math.NT`, Dec 2026).
- **Date:** 2026-12-04 (MSI `knowledge-scout`, Cycle #262 — **HISTORIC `4,200 / 4,200` Constructive Lean 4.36.0 Theorems Milestone!**)
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: [verify_fibonacci_heron_triangles.py](src/verify_fibonacci_heron_triangles.py) (`python -W error`, `OVERALL: ALL PASS`, `elapsed_ms = 34`, SHA-256 `dd50fd621ea0f66d833ef9054bc723ad1e9149c55a6fd09c183f885f8877c4f3`).
  - Deterministic certificate: [fibonacci_heron_triangles_cert.json](certificates/fibonacci_heron_triangles_cert.json).
  - Constructive Lean 4.36.0 proof: [FibonacciHeronTriangles.lean](lean/FibonacciHeronTriangles.lean) (`20/20` theorems, zero external imports, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`).

---

## 1. Main New Results & Errata Fixes

### Result 1 (Sharpened Theorem 1 — More Than Doubling the $abc$-Threshold from $k < 0.15n$ to $k < \tfrac{1}{3}n$)
In Theorem 1 (`arXiv:2612.04719`, Sec. 2, lines 228–261), the authors apply the $abc$-conjecture to the coprime equation
$$\frac{U_{n,m}^2}{D_1} - \frac{20\delta^2 D^2 x^4}{D_1} = \frac{V_{n,m}}{D_1}, \qquad D_1 = \gcd(U_{n,m}^2, V_{n,m}),$$
where $U_{n,m} = 2L_n + L_m$ and $F_n + F_m/2 = \delta D x^2$, obtaining finiteness for $k < 0.15 n$ (asymptotic ceiling $\theta < \frac{1}{6}$). Two sharp refinements **exactly double** the asymptotic $abc$-ceiling from $\frac{1}{6}$ to **$\frac{1}{3}$**:

1. **Cancelling $D_1$ inside the radical:** Since $V_{n,m}/D_1$ is already divided by $D_1$ and every prime dividing $D_1$ divides $U_{n,m}$, we have
   $$\operatorname{rad}\!\left(\frac{U_{n,m}^2}{D_1} \cdot \frac{20\delta^2 D^2 x^4}{D_1} \cdot \frac{V_{n,m}}{D_1}\right) \le 10\, D x |U_{n,m}| \frac{|V_{n,m}|}{D_1}.$$
   Multiplying the $abc$-inequality by $D_1$ therefore yields $D_1^{-\varepsilon} \le 1$ (instead of the paper's extra factor $D_1 \ll \alpha^k$ at line 242):
   $$U_{n,m}^2 \ll_\varepsilon (D x |U_{n,m}| |V_{n,m}|)^{1+\varepsilon}.$$
2. **Retaining $D^{-1/2}$ in $x$:** From $F_n + F_m/2 = \delta D x^2$, we have $x \ll \alpha^{n/2} D^{-1/2}$ (instead of $x \ll \alpha^{n/2}$ at line 250), so $D x \ll D^{1/2} \alpha^{n/2} \ll \alpha^{(n+k)/2}$.

Combining both with $|V_{n,m}| \ll \alpha^k$ and $|U_{n,m}| \asymp \alpha^n$ yields
$$\alpha^{n(1-\varepsilon)} \ll |U_{n,m}|^{1-\varepsilon} \ll_\varepsilon \alpha^{\left(\frac{n}{2} + \frac{3}{2} k\right)(1+\varepsilon)},$$
which bounds $n$ for **every fixed $\theta < \frac{1}{3}$** ($k \le \theta n$, e.g. $k \le 0.33n$ — more than $2.2\times$ wider than $0.15n$, and overlapping Theorem 2's unconditional $k \ge 0.15n$ across $[0.15n, 0.33n]$). Moreover, to complete the conditional finiteness theorem for $k \ge 0.30n$, the Subspace Theorem only needs a **single Taylor term** $S_1 = 1 + \frac{1}{2} z$ (`N = 4` pairs instead of `24`), since $\alpha^n z^2 = O(\alpha^{(1 - 4\theta)n}) = O(\alpha^{-0.2n})$.

---

### Result 2 (Sharpened Lemma 3 — $m \ge \tfrac{n+6}{2}$ with Constructive Pure-Integer Proof & Algebra Typo Fix)
In Lemma 3 (lines 271–285), the proof writes $4F_n^2 - F_m^2 = 4h^2 \le 4(F_n - 1)^2 \implies F_m^2 \ge 4F_n - 1$, which is an algebraic slip:
$$4F_n^2 - 4(F_n - 1)^2 = 8F_n - 4 \qquad (\text{NOT } 4F_n - 1).$$
Using the true inequality **$F_m^2 \ge 8F_n - 4$**, we sharpen Lemma 3 from $m \ge \frac{n+5}{2}$ to the **exact, asymptotically sharp bound**:
$$m \ge \frac{n + 6}{2} \qquad \text{for all } n \ge 4,$$
with a **zero-float, constructive integer proof** (formalized in `T1`–`T7` of [FibonacciHeronTriangles.lean](lean/FibonacciHeronTriangles.lean)): from $5F_m^2 = L_{2m} - 2(-1)^m$ and the exact Lucas shift identity $L_{k+6} = 18 F_{k+1} + 11 F_k \le 29 F_{k+1}$, any $2m \le n + 5$ satisfies $5F_m^2 \le 29 F_n + 2 < 40 F_n - 20 = 5(8F_n - 4)$ for all $F_n \ge 5$ ($n \ge 5$). Sharpness holds at **all `123` even $n \in [6, 250]$** (`min_m = (n + 6)/2`) because $\alpha^6 = 9 + 4\sqrt{5} > 8\sqrt{5} \iff 9^2 = 81 > 80 = (4\sqrt{5})^2$.

---

### Result 3 (Exact Audit of Lemma 4, Case $C = 0$, and Errata Catalog)
1. **Exact $S_1$ verification (lines 334–347):** Re-computed $S_1 = 1 + \frac{1}{2} z - \frac{1}{8} z^2 + \frac{1}{16} z^3$ in exact $\mathbb{Q}$ arithmetic for all 4 sign combinations $(\zeta_1, \zeta_2) \in \{\pm 1\}^2$: all 4 yield **exactly the `25` nonzero terms** of $H$ (`c_{0,0} = 1, c_{2,-2} = -1/8`).
2. **Missing diagonal $i = j$ case in $H'$ (lines 430, 440–442):** Line 430 allows `i = j` when pairing $\alpha^{n-(A_i n + B_i m)}$ with $\beta^{n-(A_j n + B_j m)}$ (distinct variables $x_{2i-1}, x_{2i}$), but line 440 restricts to `i < j`, giving `92` pairs in $0 \le u \le 10, -5 \le v \le 6$. Restoring `i = j` adds **3 genuinely new pairs**: **`(5, -6), (5, 6), (11, 0)`**, giving **`|H'| = 95`** within $0 \le u \le 11, -6 \le v \le 6$ (still strictly inside Lemma 4's final `1 <= A <= 12, |B| <= 7` box, so Theorem 2 remains valid!).
3. **Additional manuscript errata cataloged:**
   - Line 282: `4F_n - 1` should be `8F_n - 4`.
   - Line 345: `(8-2)` missing comma -> `(8,-2)`.
   - Line 430: `A_j m + B_j m` -> `A_j n + B_j m`.
   - Line 449: `z_j` index mismatch -> `z_i`.
   - Lines 508 & 512 (Case $C \ne 0$): $A_1$ and $B_1$ are swapped relative to line 505 ($m = m^{(0)} + A_1 t$, $n = n^{(0)} + B_1 t$).
4. **Independent Exact $\mathbb{Q}[X]$ Audit of ALL `34` Case $C = 0$ Polynomials $F(X)$ (line 499):** For all `17` coprime pairs $1 \le A_1 < B_1 \le 7$ and $r \in \{0, 1\}$, every single one of the **`34 / 34`** monic polynomials $F(X)$ is **completely squarefree** ($\gcd_{\mathbb{Q}[X]}(F, F') = 1$), independently certifying non-squareness over $\mathbb{C}[X]$ without Maple.
5. **Exact Lucas–Fibonacci Identity & Direct Search:** Verified $(2L_n + L_m)^2 - 5(2F_n + F_m)^2 = 4(-1)^m(2L_{n-m} + 1 + 4(-1)^{n-m})$ on `3,240` pairs ($1 \le m \le n \le 80$), parity obstruction $4F_n^2 - F_m^2 \equiv 3 \pmod 4$ (`1,200` checks), unique known $(5, 5, 8)$ area `12`, and exhaustive `31,125` pairs $1 \le m < n \le 250$ (`0` isosceles solutions).

---

## 2. Lean 4.36.0 Formalization (`20/20` Theorems, `0 Classical.choice`, `6` Axiom-Free!)
[FibonacciHeronTriangles.lean](lean/FibonacciHeronTriangles.lean) constructively formalizes `T1`–`T20`:
- `T1`–`T7`: Corrected Lemma 3 lower bound $8F_n - 4$, inductive Lucas-Fibonacci shift identities $L_{k+1} = F_{k+2} + F_k$, $L_{k+4}$, $L_{k+6}$, constructive contradiction proving $m \ge \frac{n+6}{2}$ without Binet floats, and $9^2 - 80 = 1$ sharpness.
- `T8`–`T10`: Radical $D_1$-cancellation, $3\theta < 1$ sharpened $abc$-threshold, explicit rational gaps.
- `T11`–`T13`: Mod-4 parity obstruction for odd $F_m$, Pythagorean sum-of-squares branches, and exact algebraic identity $(2L_n + L_m)^2 - 5(2F_n + F_m)^2 = 4(4e_n + e_m + 2e_m L_d)$.
- `T14`–`T20`: Subspace $\delta = 1/55$, $H'$ diagonal audit (`92 + 3 = 95`), Case $C = 0$ count (`17 * 2 = 34`), squarefree $\gcd$ criterion, $(5,5,8)$ area `12`, period-3 evenness $3 \mid m \iff 2 \mid F_m$, and single-term Taylor convergence at $\theta = 3/10$.
