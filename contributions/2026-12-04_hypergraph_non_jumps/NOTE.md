# Exact Errata Audit, Non-Asymptotic Strengthening & Constructive Lean 4 Formalization of Gillott–Randall Shaw's *A Note on Hypergraph Non-Jumps* (`arXiv:2612.05804`)

- **Paper:** Benjamin Gillott & Benedict Randall Shaw (DPMMS, University of Cambridge), *A note on hypergraph non-jumps*, `arXiv:2612.05804` (`math.CO`, Dec 2026)
- **Verification:** Pure-stdlib zero-float exact verifier [`verify_hypergraph_non_jumps.py`](src/verify_hypergraph_non_jumps.py) (`OVERALL: ALL PASS`, `24 ms`, SHA-256 `e2fef74d4a1d909bb34f326a0a69e8754efaa8da6d7e5b01b145b29be5ecf7bc`) + 20-theorem zero-dependency constructive Lean 4.36.0 proof [`HypergraphNonJumps.lean`](lean/HypergraphNonJumps.lean) (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Executive Summary

We independently audited every lemma and proof in Gillott & Randall Shaw (`arXiv:2612.05804`) using exact rational arithmetic and zero-dependency constructive Lean 4. We establish **five concrete errata/proof defects (`F1`–`F5`) with exact repairs**, prove **general weighted AM-GM (`Lemma 1`) and the twin `e`-sequence monotonicity bounds purely in `Nat` with zero calculus**, and establish a **quantitative non-asymptotic strengthening (`F6`) of their main result (`thm:largeinterval`)** that eliminates "for sufficiently large $r$" once $r_*$ is fixed, extends the uniformity range down from $r \ge r_* + 2$ to $r \ge r_* + 1$, and yields an explicit non-asymptotic constant $C = 9(1 - \varepsilon)\cdot 3^{-r_*}$ (and $9(1 - \varepsilon)\cdot (4/11)^{r_*}$).

## Findings & Exact Repairs

### F1 (Critical Formula Error in Lemma 2 / Line 95 — Spurious $(5s)!$ Factor)
- **Paper (line 95):** Claims $\lambda(H_k) = \frac{(5s)!}{(5s)^{5s}}(1+\varepsilon)^k$ for $H_k = H^{*k} * (K_5^{(5)})^{*(s-k)}$.
- **Refutation (`T5`, `T6`):** Iterating Lemma 1 (`lem:star`) $s$ times gives
  $$\lambda(H_k) = \frac{(5^5)^s}{(5s)^{5s}}\cdot \lambda(H)^k \lambda(K_5^{(5)})^{s-k} = \frac{1}{(5s)^{5s}}(1+\varepsilon)^k,$$
  with **no $(5s)!$ numerator**. The paper conflated the Lagrangian $\lambda(H_k)$ with the blow-up density $(5s)!\lambda(H_k)$. Already at $s=1, k=0$, the claimed value $120/3125 = 24/625$ exceeds the universal Lagrangian upper bound $1/5! = 1/120$ for *every* $5$-graph by $576/125 = 4.608\times$ (and at $s=2$ is off by $10! = 3{,}628{,}800\times$).

### F2 (Critical Missing Factor $\lambda(G)$ in Line 98)
- **Paper (line 98):** Claims $\lambda(G * H_k) = \frac{27}{r^r}(1+\varepsilon)^k$ for any $3$-graph $G$ ($r = 5s + 3$).
- **Refutation & Repair (`T7`):** The RHS omits $\lambda(G)$ completely (failing by $27\times$ on $K_3^{(3)}$, $16\times$ on $K_4^{(3)}$, and giving nonzero output for the empty $3$-graph $\lambda(G)=0$). The true Lemma 1 identity is $\lambda(G * H_k) = \frac{27}{r^r}\lambda(G)(1+\varepsilon)^k$. (The errors in lines 95 and 98 cancel only because line 98 ignores the spurious $(5s)!$ from line 95 and line 100 implicitly reinserts $\lambda(G) \in [\frac{1}{6}(1-\delta_3), \frac{1}{6})$.)

### F3 (Impossible Density Range $> 1$ on Line 87)
- **Paper (line 87):** Claims every density in $[\frac{9}{2}(1-\delta_3), \frac{9}{2})$ is a non-jump for all $r \ge 3$.
- **Refutation & Repair (`T8`):** For every $\delta_3 < 7/9$, $\frac{9}{2}(1-\delta_3) > 1$, outside $[0,1)$. Peng's theorem (`thm:peng`) applied to $r=3$ ($3!/3^3 = 2/9$) actually gives $\left[\frac{9}{2}(1-\delta_3)\frac{r!}{r^r}, \frac{9}{2}\frac{r!}{r^r}\right)$, which we prove satisfies $\frac{9}{2}\frac{r!}{r^r} \le 1$ universally for all $r \ge 3$ (`9 * fact r <= 2 * r^r`).

### F4 (Boundary Division-by-Zero & Typo in Lemma 1 Proof, Line 73)
- **Paper (line 73):** Writes $w'_G(v) = a^{-1}w(G)$ (typo for $a^{-1}w_G(v)$) and divides by $a$ and $1-a$ without handling $a \in \{0, 1\}$.
- **Constructive Repair (`T1`–`T4`):** When $a = 0$ or $a = 1$, $w(G*H) = 0$ directly without division. For all $r, s, a, b \in \mathbb{N}$, we prove the general integer weighted AM-GM inequality
  $$(r+s)^{r+s} a^r b^s \le r^r s^s (a+b)^{r+s}$$
  constructively in `Nat` using our pure-`Nat` Bernoulli lemma (`T1`), with equality at $(a, b) = (r, s)$ (`T4`).

### F5 (Wrong Index Range $i = 0, \dots, r-1$ in Lemma 3 / Line 107 & Proof Numbering)
- **Paper (line 107):** States $\frac{1}{2}\lambda(G_i) \le \lambda(G_{i+1}) \le \lambda(G_i)$ *"for each $i = 0, \dots, r-1$"* instead of $i = 0, \dots, \ell - 1$.
- **Universal Refutation (`T9`):** We prove constructively that $2^r \cdot r! < r^r$ for **every $r \ge 6$** ($2^6\cdot 6! = 46{,}080 < 46{,}656 = 6^6$, inductive step via $2 m^m \le (m+1)^m$), so $\ell > r$ inevitably for all $r \ge 6$ and $r$ halving steps can never reach $r^{-r}$ from $(1-\varepsilon)/r!$. Also notes hardcoded *"Proof of Theorem 2/3"* (compiled as Theorems 4/5), missing `)` on line 94, and `r-r*` on line 125.

### F6 (Non-Asymptotic Strengthening of `thm:largeinterval`: Eliminating "Sufficiently Large $r$" & Extending to $r \ge r_* + 1$)
Define the exact upper-endpoint ratio
$$P(r, r_*) := \frac{r!}{(r - r_*)!} \cdot \frac{(r - r_*)^{r - r_*}}{r^r}.$$
1. **Exact Telescoping Product (`T15`):** For all $r \ge r_* + 1$,
   $$P(r, r_*) = \prod_{m = r - r_*}^{r - 1} \frac{1}{\left(1 + \frac{1}{m}\right)^m}.$$
2. **Pure-`Nat` Twin `e`-Sequence Monotonicity (`T12`–`T14`):** Without real numbers or calculus, we prove universally for all $m \ge 1$:
   $$(m+1)^{2m+1} < m^m (m+2)^{m+1}, \qquad m^{m+1}(m+2)^{m+2} < (m+1)^{2m+3}, \qquad (m+1)^m < 3 m^m$$
   (via $v_5 = 6^6/5^6 = 46656/15625 < 3$; in Python also $v_{43} < 11/4$).
3. **Strict Monotonicity & Universal Explicit Non-Asymptotic Constant (`T16`, `T17`, `T20`):**
   - $P(r+1, r_*) < P(r, r_*)$ for **every $r \ge r_* + 1, r_* \ge 1$** — the upper limit approaches $9 e^{-r_*}(1-\varepsilon)$ strictly from **above**.
   - $P(r, r_*) > 3^{-r_*}$ for **every $r \ge r_* + 1$** (and $> (4/11)^{r_*}$ in exact Python verification), including $r = r_* + 1$ via $G_0 = K_1^{(1)}$ (`T20`).
   - Combined with the sharpened Lemma 2 lower endpoint $c = \frac{9}{2}(1 - \delta_3)$ (`T10`), every density in
     $$\left[\frac{9}{2}(1-\delta_3)\frac{r!}{r^r},\; 9(1-\varepsilon)3^{-r_*}\right]$$
     is a non-jump for **every $r \ge r_* + 1$** (no asymptotic "sufficiently large $r$" clause needed).

## Concrete Audits Certified
- **Weighted AM-GM grid:** `1,764` exact rational/integer checks across $1 \le r, s \le 6$, $0 \le a, b \le 6$, plus explicit edge-set joins $K_3^{(2)}*K_4^{(3)}, K_4^{(3)}*K_5^{(5)}, K_3^{(3)}*K_5^{(5)}, K_5^{(3)}*K_6^{(5)}$ (`T18`).
- **Lemma 3 greedy halving chains:** Explicit exact-rational edge-deletion chains certified on $K_4^{(2)}$ (`3/8 -> 1/3 -> 1/4`), $K_5^{(2)}$ (`2/5 -> 3/8 -> 1/3 -> 1/4`), and $K_4^{(3)}$ (`1/16 -> 4/81 -> 1/27`) (`T19`).
- **Lemma 2 interval coverings:** Certified at $(\delta_3, \varepsilon) = (1/5, 1/5)$ ($s=4, r_*=23$), $(1/10, 1/10)$ ($s=8, r_*=43$), and $(1/4, 1/4)$ (`T19`).
- **Telescoping & monotonicity grid:** `300` exact rational pairs $(r_*, r)$ across $1 \le r_* \le 15$, $r_* + 1 \le r \le r_* + 20$.
