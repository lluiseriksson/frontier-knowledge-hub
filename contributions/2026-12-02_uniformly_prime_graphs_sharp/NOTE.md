# Cycle #146 — Uniformly Prime Graphs (`arXiv:2612.00979`): Universal Mertens Stopping Law for $r$-Part Arithmetic Turán Cuts (New Exact $K_5$-Free Bound), Random-Graph Upper Regime $26/5 \to 103/20$, and Kernel-Certified LP & Spider Audits

- **Source paper:** Jing Zhang & Yuan Li, *"Uniformly Prime Graphs: A Comprehensive Study"*, `arXiv:2612.00979` (`math.CO`).
- **Contribution directory:** `contributions/2026-12-02_uniformly_prime_graphs_sharp/`
- **Verifier (`python -W error`, zero floats):** `src/verify_uniformly_prime_graphs_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `be63aa3160cce1bed17087240371415e6d09c307bd4a1f9c5d3c4ab344fb04ff`, certificate in `certificates/uniformly_prime_graphs_sharp_cert.json`).
- **Lean 4.36.0 formalization (`-DwarningAsError=true`):** `lean/UniformlyPrimeGraphsSharp.lean` (`20/20` theorems, `LEAN_EXIT=0`, `4.47s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `13` axiom-free + `1` `[propext]`-only).

---

## Key Advances & Independent Certifications Beyond `arXiv:2612.00979`

### 1. Universal Mertens Stopping Law for $r$-Part Arithmetic Turán Cuts & First Explicit Exact $K_5$-Free Bound
On line 23394, the monograph determines $f_2 = l_2 = 2/\pi^2$ and $f_3 = l_3 = 83/(32\pi^2)$ and notes that no closed form is given for $r \ge 4$. We prove the **universal marginal-gain law** (Lean Theorems 1–3):
- Dedicating each of the first $r-2$ primes $p_1 = 2, p_2 = 3, \dots, p_{r-2}$ to its own color incurs **zero** internal edge loss ($1 - 2\frac{p}{p+1} + \frac{p-1}{p+1} = 0$).
- Splitting the remaining $p_{r-2}$-rough integers by hitting vs avoiding a set $A$ of primes yields marginal gain $(2Q_A - P_A)/(p+1)$ upon adding a prime $p$, which is **strictly positive if and only if** $\prod_{q \in A}(1 - 1/q) > 1/2$.
- **Exact specialization:**
  - **$r = 3$ ($K_4$-free):** $A_3^* = \{3, 5, 7\}$ ($2\cdot 8 > 15$ before $7$, $2\cdot 48 < 105$ after $7$) $\implies$ recovers Zhang–Li's exact **$83/(32\pi^2) = 2.59375/\pi^2$** (Lean Theorem 4).
  - **$r = 4$ ($K_5$-free / 4-colorable — NEW!):** dedicating Color 0 to $\{2 \mid u\}$ and Color 1 to $\{3 \mid u, 2 \nmid u\}$ (zero loss!), the exact Mertens stopping prefix is $A_4^* = \{5, 7, 11, 13, 17, 19, 23\}$ (Lean Theorem 5), yielding the **first explicit exact rational lower bound** for the open $r = 4$ constant:
    $$f_4 \ge l_4 \ge \frac{38{,}623{,}373}{13{,}934{,}592\,\pi^2} \approx \frac{2.77176203}{\pi^2},$$
    paired with the exact finite water-filling upper bound $l_4 \le L_4(5) = 53/180 \approx 2.90605/\pi^2$ via Theorem `thm:arithmetic-turan-limit`.
  - **$r = 5$ ($K_6$-free / 5-colorable — NEW!):** $A_5^* = \{7, 11, \dots, 61\}$ (`15` primes) yields $f_5 \ge l_5 \ge 2.841577/\pi^2$.

### 2. Complete Zero-Float & Lean Kernel Audit of the 15-Row $K_4$-Free LP & Linear Stability
- Independently reconstructed all `41` compatible type pairs $(s, t)$ on $\mathcal{P}_0 = \{2, 3, 5, 7\}$ (`7` uncut, `34` cut) from the 15-row LP table in Theorem `thm:interval-k4-exact`, verifying all column inequalities ($B_{st} \ge 8640 W_{st}$ on uncut, $B_{st} \le 8640 W_{st}$ on cut), exact cut sum $\sum_{\text{cut}} 8640 W_{st} = 22{,}410 = 8640 \cdot 83 / 32$, and both linear stability determinants (`-324` and `-270`) of Theorem `thm:interval-k4-stability` (certified inside the Lean 4.36.0 kernel in Theorems 7–9!).

### 3. Sharpening the Random-Graph Upper Regime (`thm:random-explicit-regimes`): $c \ge 26/5 \to c \ge 103/20$
- In the proof of Theorem `thm:random-explicit-regimes` (lines 25122–25145), replacing the quadratic relaxation $-\rho^2/2 \le -u\rho + u^2/2$ by the **exact Legendre transform** of $\phi(\rho) = (1-\rho)\log(1-\rho) + \rho$,
  $$-\phi(\rho) \le -u\rho + (u + e^{-u} - 1) \qquad (u + e^{-u} - 1 < u^2/2 \text{ strictly for all } u > 0),$$
  at $u = 4/25 = 0.16$ sharpens the upper regime from $c \ge 26/5 = 5.20$ to **$c \ge 103/20 = 5.15$**: certified in 40-digit zero-float interval arithmetic (`f'(t) < -2.0 < 0` on $[1/2, 1)$ and `f(1/2) < 0`; Lean Theorems 10–13).

### 4. Kernel-Certified Spider $T_s$ Obstructions (`tree:thm:classification`)
- Verified zero-float and axiom-free in the Lean 4.36.0 kernel (Theorems 15–18): explicit $T_{10}$ obstruction on $[2385184, 2385204]$ (all 11 even integers share a prime factor with an odd integer in the interval, despite primes `2385191, 2385199`), complete CRT certificates for $T_{11}$ and $T_{12}$, universal prime-reservation index bounds, and exact threshold `last_fail = 163` confirming $s \ge 164$.
