# Fixed-Point-Free Involution Factorizations (`arXiv:2611.41850v1`): Exact Five-Level Low Spectrum & Dual Macroscopic Spectral Gaps, Peeled-Majorant Global Density Sharpening, and Complete All-$n$ Mode / $Q_1$ / $Q_3$ / IQR Classification With Re-Entrant $Q_3$ Island

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Source paper:** Charles Burnette, *Fixed-point-free involution factorizations, discrete limits, medians, and moments*, [`arXiv:2611.41850v1`](https://arxiv.org/abs/2611.41850v1)
- **Verification:**
  - Zero-float exact-$\mathbb{Q}$ Python verifier: [`src/verify_fpfif_spectral_gaps_density_quartiles.py`](src/verify_fpfif_spectral_gaps_density_quartiles.py) (`AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 1f2d00ea8d86d8bb`, `OVERALL: ALL PASS`, `0.54s`)
  - Zero-dependency Lean 4.36.0 kernel: [`lean/FPFIFSpectralGapsQuartiles.lean`](lean/FPFIFSpectralGapsQuartiles.lean) (`lean -DwarningAsError=true`, 4/4 theorems, 1 `[propext]`-only + 3 `[propext, Quot.sound]`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `4.94s`)

---

## Executive Summary

An *acme* permutation $\sigma \in \mathfrak{S}_{2n}$ has all cycle multiplicities even ($c_k = 2m_k$, $\sum_{k\ge 1} k m_k = n$), density $a_n = [z^n]\prod_{k\ge 1} \cosh(z^{k/2}/k)$, and fixed-point-free involution factorization count
$$X_n(\sigma) = \prod_{k \ge 1} k^{m_k} (2m_k - 1)!!, \qquad (-1)!! := 1.$$
Burnette (`arXiv:2611.41850v1`) classified $X_n \le n$ (Proposition `prop:low-factorization-counts`), proved the uniform bound $a_n < \frac{3}{2n^2}$ (Lemma `lem:global-density`), and established that the unique median $Q_2(X_n) = n$ for all $n \ge 4$ (with unique exceptions $1, 2, 2$ at $n = 1, 2, 3$).

This contribution extends Burnette's exact finite-$n$ analysis in four directions, completely without floating-point arithmetic or asymptotic error constants:

1. **Exact Five-Level Low Spectrum & Dual Macroscopic Spectral Gaps ($\forall n \ge 9$, Theorem 1):** Classifies **every** cycle type with $X_n \le 3n - 12$ for all $n \ge 9$ into exactly five types — $1^2(n-1)^2$ ($n-1$), $n^2$ ($n$), $1^2 2^2 (n-3)^2$ ($2n-6$), $2^2 (n-2)^2$ ($2n-4$), and $1^2 3^2 (n-4)^2$ ($3n-12$) — proving **two macroscopic forbidden spectral gaps** of linear width:
   $$\mathbb{P}(n < X_n < 2n - 6) = 0 \quad (\forall n \ge 7), \qquad \mathbb{P}(X_n = 2n - 5) = 0 \;\text{ and }\; \mathbb{P}(2n - 4 < X_n < 3n - 12) = 0 \quad (\forall n \ge 9).$$
2. **Peeled-Majorant Global Density Sharpening (Theorem 2):** Peeling off the exact $k=1$ factor $\cosh(\sqrt{z})$ from $F(z) = \prod_{k\ge 1}\cosh(z^{k/2}/k)$ gives the majorant $M(z) = \cosh(\sqrt{z}) G(z)$ with $G(z) = \exp(\frac{1}{2}(\operatorname{Li}_2(z) - z))$, lowering the asymptotic majorant constant from $e^{\pi^2/12}/2 \approx 1.13805$ to $\frac{1}{2}\cosh(1)e^{\pi^2/12 - 1/2} \approx 1.06511 < 9/8$. A 16-case exact rational base certificate proves $n^2 g_n < \frac{4}{5}$ ($\forall n \ge 1$) and $n^2 g_n < \frac{1381}{2000} + \frac{4(H_{n-2}-1)}{5n}$ ($\forall n \ge 2$), upgrading Burnette's Lemma `lem:global-density` ($a_n < \frac{3}{2n^2}$) to:
   $$a_n < \frac{5}{4n^2} \quad (\forall n \ge 1, \text{ peak } 9^2 a_9 \approx 1.234046), \qquad\text{and}\qquad a_n < \frac{9}{8n^2} \quad (\forall n \ge 64, \text{ sharp since } 63^2 a_{63} > 9/8).$$
3. **Complete All-$n$ Classification of Unique Mode, First Quartile $Q_1$, Third Quartile $Q_3$, and $\mathrm{IQR}(X_n)$ — Discovering a Non-Monotone 11-Degree Re-Entrant $Q_3$ Island (Theorem 3):**
   - **Unique Mode ($\forall n \ge 1$):** $\mathrm{mode}(X_n) = n$ iff $n \ne 3$, and $\mathrm{mode}(X_3) = 2$ (1-line consequence of $a_n < \frac{5}{4n^2} < \frac{1}{n^2} + \frac{1}{4(n-1)^2}$ for $n \ge 4$).
   - **Unique First Quartile ($Q_1$, $\forall n \ge 1$):** $Q_1(X_n) = n$ for all $n \ge 11$ (sharp! $Q_1 = n$ at $n=1,2$ and $Q_1 = n-1$ for $3 \le n \le 10$), proved unconditionally via the giant-cycle lower bound $a_n \ge \sum_{s=0}^{18} \frac{a_s}{2(n-s)^2}$ closing at $n \ge 37$.
   - **Unique Third Quartile ($Q_3$) & Exact $\mathrm{IQR}(X_n)$ ($\forall n \ge 1$):** Combining $a_n < \frac{9}{8n^2}$ ($n \ge 64$) with an exact $s = 0,1,2,3$ term-cancellation giant-cycle lower bound ($K = 34$, closing at $n \ge 69$) proves unconditionally that for **every $n \ge 30$**,
     $$\mathbb{P}(X_n \le 2n - 6) < \frac{3}{4} < \mathbb{P}(X_n \le 2n - 4) \implies Q_3(X_n) = 2n - 4, \quad \mathrm{IQR}(X_n) = Q_3(X_n) - Q_1(X_n) = n - 4.$$
     Surprisingly, $Q_3(X_n)$ exhibits a **non-monotone re-entrant phase transition**: it locks onto $2n - 4$ for $8 \le n \le 18$, then $\mathbb{P}(X_n \le 2n - 4)$ dips below $3/4$ on the **exact 11-degree island $19 \le n \le 29$** (minimum $\approx 0.747728$ at $n = 21$), jumping $Q_3(X_n)$ up to **$3n - 12$** ($\mathrm{IQR}(X_n) = 2n - 12$), before returning permanently to $2n - 4$ at $n = 30$.
4. **Exact Moment & Forensic Audit of `arXiv:2611.41850v1` (Theorem 4):** Confirms Burnette's integer certificate (`u_1..u_14`, `H_14/15 = 1171733/5405400 < 2/9`, `e^{5/6} < 11929/5184 < 7/3`), exact moments $\mathbb{E}X_n = d_n/a_n$ and $\mathbb{E}X_n^2 = h_n/a_n$ ($1 \le n \le 20$), and exact $j=2$ identity-domination leading ratio in Theorem `thm:higher` ($q = 3, 4$); documents two minor textual typos in the manuscript (Lemma `lem:exchange-cycles` line 140: `dn-1` for `2d-1`; Theorem `thm:formula` line 146: *"every $\sigma$ is acme"* for *"$\sigma$ is acme"*).

---

## Theorem 1: Exact Five-Level Low Spectrum & Dual Macroscopic Gaps

For every $n \ge 9$, every valid acme cycle-count profile $(r, L)$ with $r = m_1 \ge 0$, strictly increasing parts $k \ge 2$ in $L$, $r + \sum_{(k,m)\in L} km = n$, and $H(r,L) = (2r-1)!!\prod_{(k,m)\in L} k^m (2m-1)!! \le 3n - 12$ is one of **exactly five** profiles:

| Level | Cycle Type | Factorization Count $X_n$ | Exact Weight in $a_n$ | Asymptotic Mass ($\lim_{n\to\infty}$) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | $1^2(n-1)^2$ | $n - 1$ | $\frac{1}{4(n-1)^2}$ | $\frac{1}{2C} \approx 0.236249$ |
| 2 | $n^2$ | $n$ | $\frac{1}{2n^2}$ | $\frac{1}{C} \approx 0.472498$ |
| *Gap 1* | *(empty for $n \ge 7$)* | $(n, 2n-6)$ | $0$ | $0$ |
| 3 | $1^2 2^2 (n-3)^2$ | $2n - 6$ | $\frac{1}{32(n-3)^2}$ | $\frac{1}{16C} \approx 0.029531$ |
| *Gap 1b* | *(empty for $n \ge 9$)* | $2n - 5$ | $0$ | $0$ |
| 4 | $2^2 (n-2)^2$ | $2n - 4$ | $\frac{1}{16(n-2)^2}$ | $\frac{1}{8C} \approx 0.059062$ |
| *Gap 2* | *(empty for $n \ge 9$)* | $(2n-4, 3n-12)$ | $0$ | $0$ |
| 5 | $1^2 3^2 (n-4)^2$ | $3n - 12$ | $\frac{1}{72(n-4)^2}$ | $\frac{1}{36C} \approx 0.013125$ |

The threshold $n \ge 9$ is sharp: at $n = 8$, $2n - 4 = 12 = 3n - 12$ causes $2^2 6^2$ and $1^2 3^2 4^2$ to collide at $X_8 = 12$; at $n = 6$, $2n - 6 = 6 = n$ causes $1^2 2^2 3^2$ and $6^2$ to collide at $X_6 = 6$.

**Lean 4 Formalization:** [`all_n_five_level_low_spectrum_and_gaps`](lean/FPFIFSpectralGapsQuartiles.lean) proves this universally for all $n \ge 9$ directly over arbitrary cycle-count lists using only `[propext, Quot.sound]` (`0 Classical.choice`).

---

## Theorem 2: Peeled-Majorant Global Density Bounds

Since $(2m)! \ge 2^m m!$ for $m \ge 0$, keeping the $k=1$ factor exact gives
$$F(z) = \cosh(\sqrt{z})\prod_{k\ge 2}\cosh\!\left(\frac{z^{k/2}}{k}\right) \preceq M(z) := \cosh(\sqrt{z})\,G(z), \qquad G(z) := \exp\!\left(\frac{1}{2}\bigl(\operatorname{Li}_2(z) - z\bigr)\right) = \sum_{n\ge 0} g_n z^n.$$
Logarithmic differentiation yields $g_0 = 1$, $g_1 = 0$, and $n g_n = \frac{1}{2}\sum_{j=2}^{n} \frac{g_{n-j}}{j}$. Using $\pi < \frac{355}{113} \implies \pi^2 < \frac{987}{100}$ and $\frac{\pi^2}{12} - \frac{1}{2} < \frac{129}{400}$, a 6-term rational Taylor/geometric tail bound certifies $G(1) < \frac{1381}{1000}$.

- **Step 1 ($n^2 g_n < \frac{4}{5}$, $\forall n \ge 1$):** All 16 base cases $1 \le n \le 16$ satisfy $n^2 g_n < \frac{4}{5}$ (certified decidably in Lean 4). For $n \ge 17$, reindexing gives
  $$n^2 g_n = \frac{1}{2}\sum_{k=0}^{n-2} g_k + \frac{1}{2}\sum_{k=2}^{n-2} \frac{k g_k}{n-k} < \frac{1381}{2000} + \frac{4}{5}\frac{H_{n-2} - 1}{n}.$$
  Since $H_6 - 1 = \frac{29}{20} > \frac{8}{7}$, $(H_{n-2}-1)/n$ is strictly decreasing for all $n \ge 8$, and at $n = 17$ the RHS is $< \frac{4}{5}$.
- **Step 2 (Convolution $M_n = \sum_{m=0}^n \frac{g_{n-m}}{(2m)!}$):** Splitting $m \in \{0,1,2,3\}$, $4 \le m \le \lfloor n/2 \rfloor$ (bounded by $4\cdot\frac{4}{5}\cdot\frac{1}{39600}$), and $m > \lfloor n/2 \rfloor$ (bounded by $\frac{2n^2}{(n+1)!}$) gives a strictly decreasing elementary upper bound $\mathrm{UB}(n)$ for $n \ge 17$:
  - $\mathrm{UB}(26) < \frac{5}{4}$ + exact $n^2 a_n < \frac{5}{4}$ for $1 \le n \le 25$ (global peak at $n=9$, $81 a_9 \approx 1.234046$) $\implies \mathbf{a_n < \frac{5}{4n^2}}$ **for all $n \ge 1$**.
  - $\mathrm{UB}(104) < \frac{9}{8}$ + exact $n^2 a_n < \frac{9}{8}$ for $64 \le n \le 103$ (and $63^2 a_{63} \approx 1.125129 > \frac{9}{8}$) $\implies \mathbf{a_n < \frac{9}{8n^2}}$ **for all $n \ge 64$**.

---

## Theorem 3: Complete All-$n$ Mode, $Q_1$, $Q_3$, and $\mathrm{IQR}(X_n)$

| Range of $n$ | Unique Mode | Unique $Q_1$ | Unique Median $Q_2$ | Unique $Q_3$ | Exact $\mathrm{IQR} = Q_3 - Q_1$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $n = 1$ | $1$ | $1$ | $1$ | $1$ | $0$ |
| $n = 2$ | $2$ | $2$ | $2$ | $[2,3]$ (tie at $3/4$) | $[0,1]$ |
| $n = 3$ | $2$ | $2$ | $2$ | $3$ | $1$ |
| $n = 4, 5, 6$ | $n$ | $n-1$ | $n$ | $n$ | $1$ |
| $n = 7$ | $7$ | $6$ | $7$ | $8$ | $2$ |
| $8 \le n \le 10$ | $n$ | $n-1$ | $n$ | $2n - 4$ | $n - 3$ |
| $11 \le n \le 18$ | $n$ | $n$ | $n$ | $2n - 4$ | $n - 4$ |
| **$19 \le n \le 29$ (re-entrant island)** | **$n$** | **$n$** | **$n$** | **$3n - 12$** | **$2n - 12$** |
| **$n \ge 30$ (all $n \ge 30$)** | **$n$** | **$n$** | **$n$** | **$2n - 4$** | **$n - 4$** |

**Proof of all-$n$ closures (zero floats, formalized in Lean 4):**
- **Mode ($n \ge 4$):** $a_n < \frac{5}{4n^2} < \frac{1}{n^2} + \frac{1}{4(n-1)^2} \implies \mathbb{P}(X_n > n) < \mathbb{P}(X_n = n)$ and $\mathbb{P}(X_n < n) < \mathbb{P}(X_n = n)$.
- **$Q_1$ ($n \ge 37$):** Giant-cycle lower bound $a_n \ge \sum_{s=0}^{18}\frac{a_s}{2(n-s)^2}$ with $\sum_{s=1}^{18} a_s > \frac{210879}{200000}$ forces $(n-1)^2 a_n > 1 \implies \mathbb{P}(X_n < n) < \frac{1}{4}$.
- **$Q_3$ lower tail ($\mathbb{P}(X_n \le 2n-6) < \frac{3}{4}$, $n \ge 69$):** Cancelling $s = 0,1,2,3$ term-by-term in $a_n \ge \sum_{s=0}^{34} \frac{a_s}{2(n-s)^2}$ reduces the inequality to $\sum_{s=4}^{34} a_s > \frac{107}{360}$ (exact value $\approx 0.297968 > 0.297222$).
- **$Q_3$ upper tail ($\mathbb{P}(X_n \le 2n-4) > \frac{3}{4}$, $n \ge 64$):** Follows in one line from $a_n < \frac{9}{8n^2}$ since $\frac{3}{4}\cdot\frac{9}{8n^2} = \frac{27}{32n^2} < \frac{1}{4(n-1)^2} + \frac{1}{2n^2} + \frac{1}{32(n-3)^2} + \frac{1}{16(n-2)^2}$.

---

## Scope & Honest Limitations

- All finite-$n$ inequalities, the universal all-$n \ge 9$ 5-level spectrum theorem, and the algebraic reductions for Mode, $Q_1$, and $Q_3$ are proved unconditionally with zero floats and zero `Classical.choice` in Lean 4.
- The single real-analytic input $\pi < \frac{355}{113}$ (used solely to bound $G(1) = \exp(\pi^2/12 - 1/2) < \frac{1381}{1000}$, parallel to Burnette's $\pi^2 < 10$) is standard classical elementary arithmetic; all rational consequences of $\pi^2 < \frac{987}{100}$ are verified in exact $\mathbb{Q}$.
- Burnette's manuscript is mathematically solid on every exact theorem and certificate audited; only two minor typographical slips (Lemma `lem:exchange-cycles` line 140 `dn-1` and Theorem `thm:formula` line 146 *"every $\sigma$ is acme"*) were found.
