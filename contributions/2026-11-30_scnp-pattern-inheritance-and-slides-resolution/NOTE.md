# Unconditional All-$n$ Resolution of the An–Tung–Zhang 'If' Direction ($4231$/$1324$), Universal Frozen-Background Pattern Inheritance, and Complete Negative Resolution of Shah's Slides Open Problem (`arXiv:2611.37903v1`)

**Author:** Lluis Eriksson (`editor@airr.science`, Independent Researcher, Östersund, Sweden)  
**Date:** 2026-11-30  
**Target Paper:** Kian C. Shah, *A counterexample to the conjecture on single-chain Newton polytopes of Postnikov–Stanley polynomials*, [`arXiv:2611.37903v1`](https://arxiv.org/abs/2611.37903) (27 November 2026), resolving Conjecture 6.2 of An–Tung–Zhang (`arXiv:2411.16654`, *Algebr. Comb.* 8:6, 2025) and Open Problems 1 & 3 of Shah.  
**License:** CC-BY-4.0 (note), MIT (Python verifier & Lean 4.36.0 kernel).  
**Verification Artifacts:**
- Zero-float pure-stdlib Python verifier: [`src/verify_scnp_pattern_slides.py`](src/verify_scnp_pattern_slides.py) (`OVERALL: ALL PASS`, `SHA256-16: 074ad8117d116307`, `0` float literals, `0 float()`, `0 ast.Div`, `python -W error`).
- Zero-dependency Lean 4.36.0 kernel: [`lean/ScnpPatternSlides.lean`](lean/ScnpPatternSlides.lean) (`lean -DwarningAsError=true` EXIT 0, **10/10 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Executive Summary

In `arXiv:2611.37903v1`, Shah disproved the *'only if'* direction of An, Tung, and Zhang's SCNP Conjecture (`Conjecture 1.1` / `ATZ Conjecture 6.2`) at $n = 6$ via $214365 \le 541632$, while noting in **Open Problem 1 (`open:inherit`)** that even the *'if'* direction—that every $w \in \mathbb{S}_n$ containing $4231$ (and dually every $u \in \mathbb{S}_n$ containing $1324$) admits a Postnikov–Stanley polynomial $\mathfrak{D}_u^w$ without SCNP—remained unproved beyond exhaustive enumeration for $n \le 10$, and asking in **Open Problem 3 (`open:slides`)** whether every bad pair admits two competing chains differing by a slide (moving the first step to the end).

We establish four complete, machine-verified results:

1. **Theorem 1 (Unconditional All-$n$ Resolution of the An–Tung–Zhang `'If'` Direction for $4231$ and $1324$):** For **every** $n \ge 4$ and **every** permutation $w \in \mathbb{S}_n$ containing $4231$, there exists an explicit $u \le w$ in $\mathbb{S}_n$ such that $\mathfrak{D}_u^w$ does **not** have SCNP. Dually (by value-reversal $v \mapsto w_0 v$, Shah Lemma 2.1), for **every** $n \ge 4$ and **every** $u \in \mathbb{S}_n$ containing $1324$, there exists an explicit $w \ge u$ such that $\mathfrak{D}_u^w$ does **not** have SCNP. The proof is completely elementary, zero-computer, and formally proved for **all $r \ge 4$** in Lean 4.36.0 (`atz_if_direction_all_r`, `0 Classical.choice`) via:
   - **Universal Cap Lemma (`count_t0last_le_one`):** The longest transposition $t_{1,r}$ occurs **at most once** in any saturated Bruhat chain of $\mathbb{S}_r$.
   - **Consecutive-Value Ascent Existence (`exists_consecutive_ascent`):** After reducing to any bounding box $B$ of a $4231$-occurrence, the standardized $\tilde{w} \in \mathbb{S}_r$ has $\tilde{w}(1)=r$, $\tilde{w}(r)=1$, and a consecutive-value ascent $2 \le i_2 < i_3 \le r-1$ with $\tilde{w}(i_3) = \tilde{w}(i_2) + 1 = b + 1$.
   - **Explicit Closed-Form Witness Chains $C_L, C_R$ (`explicit_CL_CR_all_r`):** Setting $\tilde{u} := \tilde{w}\, t_{1,r}\, t_{i_2, i_3}$ gives exact length $\ell(\tilde{w}) - \ell(\tilde{u}) = 2r - 4$, and two explicit two-phase saturated chains $C_L, C_R$ of length $2r - 4$ with $g_{C_L}(W_R) = r - 3$ ($r - 1$ steps touching pos $1$) and $g_{C_R}(W_L) = r - 3$ ($r - 1$ steps touching pos $r$). Any dominant chain $C$ would need $\ge (r-1)+(r-1)-(2r-4) = 2$ steps equal to $t_{1,r}$, contradicting the Universal Cap Lemma.

2. **Theorem 2 (Universal Frozen-Background & Gap-Splitting Pattern Inheritance Theorem):** For **any** bad pair $(u_0, w_0)$ in $\mathbb{S}_r$ (including all eight minimal bad patterns of Shah's Table 2 and any hypothetical larger minimal patterns) and **any** $w \in \mathbb{S}_n$ containing $w_0$ on a bounding-box-closed subset $B = \{k_1 < \dots < k_r\}$ (in particular, any sequence of exterior/boundary insertions with $p \in \{1, m+1\}$ or $v \in \{1, m+1\}$), the frozen-background lift $u \le w$ satisfies $[u, w] \cong [u_0, w_0]$ as posets and $\mathfrak{D}_u^w(x_1, \dots, x_{n-1}) = \mathfrak{D}_{u_0}^{w_0}(y_1, \dots, y_{r-1})$ under the gap-splitting substitution $y_m = \sum_{c = k_m}^{k_{m+1}-1} x_c$. Setting $x_{k_m} = z_m$ and all other $x_c = 0$ recovers $\mathfrak{D}_{u_0}^{w_0}$ identically (`gap_splitting_preserves_non_scnp`), proving badness is inherited unconditionally.
   - *Honest Scope Boundary:* Interior insertions ($2 \le p \le m$ and $2 \le v \le m$) into arbitrary bad patterns *other than* $4231$/$1324$ remain open in general, though we exhaustively verified `25/25` lifts of $(1324, 4231)$ in $\mathbb{S}_5$ and `49/49` lifts of Shah's $(214365, 541632)$ in $\mathbb{S}_7$ (`32` with $\Delta\ell = 0$, `13` with $\Delta\ell = 2$, `4` with $\Delta\ell = 4$; `0` failures).

3. **Theorem 3 (Complete Negative Resolution of Shah's Open Problem 3 `open:slides`):** Slides are **not** general—refuted already at $n = 5$ and on Shah's own headline counterexample at $n = 6$:
   - Across all `77` bad pairs in $\mathbb{S}_5$, **`14` bad pairs** have **zero** pairs of competing chains differing by an exact slide (moving the first step to the end, Shah Lemma 4.2).
   - **`8` bad pairs in $\mathbb{S}_5$**—four of length `6` (`21435 <= 45231`, `14235 <= 52431`, `13425 <= 53241`, `13254 <= 53412`, each with `648` chains and `12` competing chains across `2` minimal window vectors) and four of length `7`—satisfy the even stronger obstruction $A = B = C = 0$: **no** competing chain's first value swap even occurs as the last value swap of **any** competing chain of the other minimal window vector! Certified directly in the Lean 4.36.0 kernel (`cert_refute_open_problem_3_s5`, `0 Classical.choice`).
   - On Shah's own headline counterexample `214365 <= 541632` (`80` vertices, `260` covers, `2,688` chains, `81` monomials, max single chain `73`, `6` minimal window vectors, `22` competing chains): **zero** pairs of competing chains differ by an exact slide (`A = 0`), a reordered-tail boundary slide (`B = 0`), or even an arbitrary-position single-value-swap reinsertion (`D = 0`).
   - Moreover, **`24` bad pairs in $\mathbb{S}_5$**—starting at the length-4 Boolean cube `13254 <= 42351` (`16` vertices, `24` chains, `4` competing chains)—have **zero** competing $\pm 1$-shifts (Shah Lemma 4.1), because gap-splitting stretches the slide $t_{13} \leftrightarrow t_{24}$ into a stretched slide $t_{13} \leftrightarrow t_{25}$ (`cert_refute_pm1_shift_length4`).

4. **Theorem 4 (Bonus Structural Observation — Minimal-Box Layered Interior):** Choosing a $4231$-occurrence minimizing box size $r = |B|$ forces the standardized interior $\pi \in \mathbb{S}_{r-2}$ to avoid both $231$ and $312$, hence to be a **layered permutation** $\pi = \delta_{c_1} \oplus \dots \oplus \delta_{c_t}$ ($t \ge 2$). Notably, our proof of Theorem 1 does not even require minimality of the box—any bounding box of any $4231$-occurrence works immediately!

---

## 1. Proof of Theorem 1 (All-$n$ Resolution of the An–Tung–Zhang `'If'` Direction)

We work with 1-indexed notation in prose (`1..r`) matching Shah's conventions (Lean uses 0-indexed `0..r-1`).

### 1.1 Universal Cap Lemma (`count_t0last_le_one`)

**Lemma 1.1.** *In any saturated Bruhat chain $\sigma_0 \lessdot \sigma_1 \lessdot \dots \lessdot \sigma_\ell$ in $\mathbb{S}_r$ ($r \ge 2$), the longest transposition $t_{1,r}$ occurs at most once.*

*Proof.* At each cover $\sigma \lessdot \sigma t_{i,j}$ ($1 \le i < j \le r$), we have $\sigma(i) < \sigma(j)$. Thus $\sigma_s(1)$ is monotonically non-decreasing in $s$ and $\sigma_s(r)$ is monotonically non-increasing in $s$. If $t_{1,r}$ occurs at step $s$, then $\sigma_s(1) < \sigma_s(r)$ before the step and $\sigma_{s+1}(1) = \sigma_s(r) > \sigma_s(1) = \sigma_{s+1}(r)$ immediately afterward. For all $s' \ge s + 1$, $\sigma_{s'}(1) \ge \sigma_{s+1}(1) > \sigma_{s+1}(r) \ge \sigma_{s'}(r)$, so $t_{1,r}$ can never be a valid upward cover again. $\blacksquare$

### 1.2 Inclusion-Exclusion Obstruction (`no_dominant_chain_all_r`)

Let $W_L := \{1, \dots, r-2\}$ (steps not touching position $r$) and $W_R := \{2, \dots, r-1\}$ (steps not touching position $1$).

**Lemma 1.2.** *For every $r \ge 4$ and every saturated chain $C$ in $\mathbb{S}_r$ of length $|C| = 2r - 4$, it is impossible that $g_C(W_R) \le r - 3$ and $g_C(W_L) \le r - 3$ simultaneously.*

*Proof.* Every step $t_{i,j}$ ($1 \le i < j \le r$) satisfies
$$\mathbf{1}_{i=1 \wedge j=r} + \mathbf{1}_{i \ne 1} + \mathbf{1}_{j \ne r} \ge 1.$$
Summing over all $2r - 4$ steps of $C$ gives
$$2r - 4 = |C| \le \#\{t_{1,r} \in C\} + g_C(W_R) + g_C(W_L).$$
If $g_C(W_R) \le r - 3$ and $g_C(W_L) \le r - 3$, then by Lemma 1.1 we obtain $2r - 4 \le 1 + (r - 3) + (r - 3) = 2r - 5$, a contradiction. $\blacksquare$

### 1.3 Consecutive-Value Ascent Existence (`exists_consecutive_ascent`)

**Lemma 1.3.** *Let $\tilde{w} \in \mathbb{S}_r$ ($r \ge 4$) satisfy $\tilde{w}(1) = r$, $\tilde{w}(r) = 1$, and contain an interior ascent $2 \le a < c \le r - 1$ with $\tilde{w}(a) < \tilde{w}(c)$. Then there exists $b \in \{2, \dots, r-2\}$ such that $2 \le \tilde{w}^{-1}(b) < \tilde{w}^{-1}(b+1) \le r - 1$.*

*Proof.* If $\tilde{w}^{-1}(t+1) < \tilde{w}^{-1}(t)$ for all $t \in \{2, \dots, r-2\}$, then by transitivity $\tilde{w}^{-1}(y) < \tilde{w}^{-1}(x)$ for all $2 \le x < y \le r - 1$. Applying this to $x = \tilde{w}(a) < \tilde{w}(c) = y$ yields $c < a$, contradicting $a < c$. Hence some $b \in \{2, \dots, r-2\}$ satisfies $\tilde{w}^{-1}(b) < \tilde{w}^{-1}(b+1)$; since $\tilde{w}(1) = r$ and $\tilde{w}(r) = 1$, both positions lie in $\{2, \dots, r-1\}$. $\blacksquare$

### 1.4 Closed-Form Witness Chains $C_L$ and $C_R$ (`explicit_CL_CR_all_r`)

Let $i_2 := \tilde{w}^{-1}(b) < \tilde{w}^{-1}(b+1) =: i_3$ ($2 \le i_2 < i_3 \le r - 1$), and define
$$\tilde{u} := \tilde{w}\, t_{1,r}\, t_{i_2, i_3},$$
so that $\tilde{u}(1) = 1$, $\tilde{u}(r) = r$, $\tilde{u}(i_2) = b + 1$, $\tilde{u}(i_3) = b$, and $\tilde{u}(j) = \tilde{w}(j)$ for all other $j$.

- **Exact length $\ell(\tilde{w}) - \ell(\tilde{u}) = 2r - 4$:** Relative to the interior restriction $\tilde{w}|_{\{2,\dots,r-1\}}$, placing $r$ at position $1$ and $1$ at position $r$ adds $(r - 1) + (r - 2) = 2r - 3$ inversions to $\tilde{w}$ and $0$ to $\tilde{u}$. Swapping the *consecutive* values $b$ and $b + 1$ at $i_2 < i_3$ creates **exact $+1$** inversion in $\tilde{u}$ (namely $(b+1, b)$), since every other value $y \notin \{b, b+1\}$ satisfies either $y < b < b+1$ or $b < b+1 < y$ and therefore preserves its relative order with both $b$ and $b+1$. Hence $\ell(\tilde{w}) - \ell(\tilde{u}) = (2r - 3) - 1 = 2r - 4$.

- **Explicit Left Chain $C_L$ (length $2r - 4$, $g_{C_L}(W_R) = r - 3$):**
  1. *Phase 1 ($r - 1$ steps, all touching position $1$):* For $k = 2, 3, \dots, r$ in order, swap position $1$ (currently holding $k - 1$) with position $\tilde{u}^{-1}(k)$ (holding $k$). Every step swaps consecutive values $(k - 1, k)$, hence is automatically a Bruhat cover. Because the targets $\tilde{u}^{-1}(2), \dots, \tilde{u}^{-1}(r)$ are pairwise distinct and $\ne 1$, the resulting state $v_L$ has closed form
     $$v_L(1) = r, \qquad v_L(j) = \tilde{u}(j) - 1 \quad (2 \le j \le r),$$
     so $v_L(i_2) = b$, $v_L(i_3) = b - 1$, $v_L(r) = r - 1$, and $v_L(j) = \tilde{w}(j) - 1$ elsewhere.
  2. *Phase 2 ($r - 3$ steps, all touching position $r$ and avoiding position $1$):* Walk position $r$ downward through the ordered list $(r - 2, \dots, b + 1, b - 1, \dots, 2, 1)$ (skipping $b$, which already sits at $i_2$):
     - *Phase 2a ($r - 2 - b$ steps):* swap $v_L^{-1}(t)$ with $r$ for $t = r - 2, \dots, b + 1$ (consecutive values $(t, t+1)$, hence covers), reaching $v_M$ with $v_M(r) = b + 1$ and $v_M(i_3) = b - 1$.
     - *Jump step (1 step):* swap $(i_3, r)$ carrying $(b - 1, b + 1)$. The only intermediate value is $b$, which sits at $i_2 < i_3$ and hence never lies in $(i_3, r)$—so $(i_3, r)$ is a valid Bruhat cover!
     - *Phase 2b ($b - 2$ steps):* swap with $r$ for $t = b - 2, \dots, 1$ (consecutive values $(t, t+1)$, hence covers), arriving identically at $\tilde{w}$.
  Total steps: $(r - 1) + (r - 3) = 2r - 4$; steps touching $1$: $r - 1$; hence $g_{C_L}(W_R) = r - 3$.

- **Explicit Right Chain $C_R$ (length $2r - 4$, $g_{C_R}(W_L) = r - 3$):**
  1. *Phase 1 ($r - 1$ steps, all touching position $r$):* For $k = r - 1, r - 2, \dots, 1$ in order, swap $\tilde{u}^{-1}(k)$ with position $r$ (consecutive values $(k, k+1)$), reaching
     $$v_R(r) = 1, \qquad v_R(j) = \tilde{u}(j) + 1 \quad (1 \le j \le r - 1),$$
     so $v_R(1) = 2$, $v_R(i_2) = b + 2$, $v_R(i_3) = b + 1$, and $v_R(j) = \tilde{w}(j) + 1$ elsewhere.
  2. *Phase 2 ($r - 3$ steps, all touching position $1$ and avoiding position $r$):* Walk position $1$ upward through $(3, \dots, b, b + 2, \dots, r)$ (skipping $b + 1$, already at $i_3$):
     - *Phase 2a ($b - 2$ steps):* consecutive swaps $(t - 1, t)$ for $t = 3, \dots, b$, reaching $w_M$ with $w_M(1) = b$ and $w_M(i_2) = b + 2$.
     - *Jump step (1 step):* swap $(1, i_2)$ carrying $(b, b + 2)$. The only intermediate value is $b + 1$, which sits at $i_3 > i_2$ and hence never lies in $(1, i_2)$—valid Bruhat cover!
     - *Phase 2b ($r - 2 - b$ steps):* consecutive swaps $(t - 1, t)$ for $t = b + 3, \dots, r$, arriving identically at $\tilde{w}$.
  Total steps: $(r - 1) + (r - 3) = 2r - 4$; steps touching $r$: $r - 1$; hence $g_{C_R}(W_L) = r - 3$.

By Lemma 1.2 and Shah Lemma 1.1(2), **no** dominant chain exists in $[\tilde{u}, \tilde{w}]$! Combining this with Theorem 2 below immediately closes the `'if'` direction of Conjecture 1.1(b) (and dually 1.1(a)) for **all $n \ge 4$**. $\blacksquare$

---

## 2. Proof of Theorem 2 (Universal Frozen-Background & Gap-Splitting Reduction)

**Theorem 2.** *Let $w \in \mathbb{S}_n$, let $B = \{k_1 < k_2 < \dots < k_r\} \subseteq [n]$ be a bounding-box-closed subset for $w$—meaning $k \in [k_1, k_r]$ and $v_{\min} \le w(k) \le v_{\max}$ implies $k \in B$, where $v_{\min} = \min_{j \in B} w(j)$ and $v_{\max} = \max_{j \in B} w(j)$. Let $w_0 \in \mathbb{S}_r$ be the standardization of $(w(k_1), \dots, w(k_r))$. For any $u_0 \le w_0$ in $\mathbb{S}_r$, define $u \in \mathbb{S}_n$ by keeping $u(j) = w(j)$ for $j \notin B$ and replacing $w|_B$ by the values $\{w(k) : k \in B\}$ permuted according to $u_0$. Then:*
1. *$u \le w$, and every $\pi \in [u, w]$ satisfies $\pi(j) = w(j)$ for all $j \notin B$.*
2. *Restriction to $B$ is a poset isomorphism $[u, w] \xrightarrow{\sim} [u_0, w_0]$ mapping each cover $(k_a, k_b)$ to $(a, b)$.*
3. *Under the gap-splitting substitution $y_m := \sum_{c = k_m}^{k_{m+1}-1} x_c$ ($1 \le m \le r - 1$), every chain $C \in [u, w]$ corresponding to $C_0 \in [u_0, w_0]$ satisfies $m_C(x_1, \dots, x_{n-1}) = m_{C_0}(y_1, \dots, y_{r-1})$ and $\mathfrak{D}_u^w(x) = \mathfrak{D}_{u_0}^{w_0}(y)$.*
4. *If $(u_0, w_0)$ is bad, then $(u, w)$ is bad.*

*Proof.*
- $u \le w$: Any sequence of upward transpositions taking $u_0$ to $w_0$ translates to upward transpositions on $B$ taking $u$ to $w$, and every upward transposition strictly increases Bruhat order.
- Frozen exterior: For $j < k_1$, $u(1) = w(1), \dots, u(k_1 - 1) = w(k_1 - 1)$. By induction on $j = 1, \dots, k_1 - 1$, the prefix Bruhat criterion ($\{u(1), \dots, u(j)\}_{\mathrm{sort}} \le \{\pi(1), \dots, \pi(j)\}_{\mathrm{sort}} \le \{w(1), \dots, w(j)\}_{\mathrm{sort}}$) forces $\pi(j) = w(j)$ for all $\pi \in [u, w]$. Symmetrically, the suffix criterion forces $\pi(j) = w(j)$ for all $j > k_r$. For $j \in (k_1, k_r) \setminus B$, bounding-box closure forces $w(j) < v_{\min}$ or $w(j) > v_{\max}$. Applying the exact same prefix/suffix induction to the inverse interval $u^{-1} \le \pi^{-1} \le w^{-1}$ (which has $u^{-1}(y) = w^{-1}(y)$ for all $y < v_{\min}$ and all $y > v_{\max}$) forces $\pi^{-1}(y) = w^{-1}(y)$ for all such $y$, hence $\pi(j) = w(j)$ for all $j \notin B$.
- Poset isomorphism & gap-splitting: Because every $j \in (k_1, k_r) \setminus B$ has $w(j) \notin [v_{\min}, v_{\max}]$, it can never lie strictly between two values in $[v_{\min}, v_{\max}]$, hence never blocks a Bruhat cover between positions in $B$. Thus covers in $[u, w]$ are in exact bijection with covers in $[u_0, w_0]$, and a cover $(k_a, k_b)$ carries label $\sum_{c = k_a}^{k_b - 1} x_c = \sum_{m = a}^{b - 1} y_m$.
- Badness inheritance: Specializing $x_{k_m} \mapsto z_m$ ($1 \le m \le r - 1$) and $x_c \mapsto 0$ for all $c \notin \{k_1, \dots, k_{r-1}\}$ maps $y_m \mapsto z_m$, so $\supp(m_C) \cap \{\gamma_c = 0 \;\forall c \notin \{k_1, \dots, k_{r-1}\}\} = \supp(m_{C_0})$. By `gap_splitting_preserves_non_scnp`, a dominant chain for $[u, w]$ would map to a dominant chain for $[u_0, w_0]$. $\blacksquare$

**Corollary 2.1 (Universal Exterior Pattern Inheritance).** *For EVERY bad permutation $w_0 \in \mathbb{S}_m$, inserting any element $(p, v)$ on the boundary ($p \in \{1, m+1\}$ or $v \in \{1, m+1\}$) preserves badness unconditionally.*

---

## 3. Complete Negative Resolution of Open Problem 3 (`open:slides`)

Shah's Open Problem 3 asks whether every bad pair $u \le w$ admits two competing chains differing by moving the first step to the end (a *slide*, Shah Lemma 4.2). We audit five progressively weaker notions across all competing chain pairs $(C_1, C_2)$ with distinct minimal window vectors:

| Metric | Meaning | `1324 <= 4231` ($\mathbb{S}_4$) | `21435 <= 45231` ($\mathbb{S}_5$, len 6) | `13254 <= 42351` ($\mathbb{S}_5$, len 4) | `214365 <= 541632` ($\mathbb{S}_6$, Shah Thm 1) |
|---|---|---:|---:|---:|---:|
| Total chains / `#min_gv` / `#comp` | Interval structure | 24 / 2 / 4 | 648 / 2 / 12 | 24 / 2 / 4 | 2,688 / 6 / 22 |
| `A` (exact slide) | $C_1[2..k] = C_2[1..k-1]$ | 2 | **0** | 2 | **0** |
| `B` (reordered-tail slide) | Same tail multiset + $\mathrm{vs}_1(1) = \mathrm{vs}_2(k)$ | 2 | **0** | 2 | **0** |
| `C` (boundary value-swap match) | $\mathrm{vs}_1(1) = \mathrm{vs}_2(k)$ | 4 | **0** | 4 | 16 |
| `D` (any-position val-swap slide) | Multiset diff 1 carrying same value swap | 4 | 20 | 4 | **0** |
| `E` ($\pm 1$-shift, Lemma 4.1) | Multiset diff 1 shifted by $\pm 1$ | 4 | 40 | **0** | 154 |

- **Refutation at $n = 5$ (`21435 <= 45231`):** Its `12` competing chains split into `gv[0]` (`10` chains: first value swaps $\{(1,4), (2,3), (4,5)\}$, last value swaps $\{(1,2), (2,5), (3,4)\}$) and `gv[1]` (`2` chains: first value swaps $\{(2,3), (3,5)\}$, last value swaps $\{(1,3), (3,4)\}$). The sets of first and last value swaps are **completely disjoint** across all competing chains (`A = B = C = 0`)! In total, **14 of 77** bad pairs in $\mathbb{S}_5$ have `A = 0` and **8 of 77** have `A = B = C = 0`.
- **Refutation on Shah's own counterexample (`214365 <= 541632`):** All `22` competing chains have **`A = B = D = 0`**: not even an arbitrary-position single-value-swap reinsertion connects two competing chains of different window vectors.
- **Refutation of $\pm 1$-shift universality at length 4 (`13254 <= 42351`):** Obtained from `1324 <= 4231` by inserting $(p=4, v=5)$, gap-splitting stretches the competing shift $t_{13} \leftrightarrow t_{24}$ to $t_{13} \leftrightarrow t_{25}$ (length `2` vs length `3`), giving **`E = 0`** (`24` of `77` bad pairs in $\mathbb{S}_5$ have `E = 0`).

---

## 4. Verification Summary

- **Python (`python -W error src/verify_scnp_pattern_slides.py`):**
  - Check 1: `867/867` non-decreasing-interior permutations $(r, \mathrm{mid}, 1)$ for $r = 4..8$ + high-order witnesses up to $\mathbb{S}_{38}$ verified 100% with closed-form $C_L, C_R$.
  - Check 2: All `1 + 17 + 207 = 225` permutations $w \in \mathbb{S}_4 \cup \mathbb{S}_5 \cup \mathbb{S}_6$ containing $4231$ verified for minimal-box $231$/$312$-avoidance, exact frozen-background poset isomorphism, and non-SCNP.
  - Check 3: `25/25` lifts of `(1324, 4231)` in $\mathbb{S}_5$ (`16/16` boundary exact poset isomorphisms + gap-splitting recovery) and `49/49` lifts of `(214365, 541632)` in $\mathbb{S}_7$ (`24/24` boundary exact isomorphisms; `dlen` histogram `0:32, 2:13, 4:4`).
  - Check 4: All `77` bad pairs in $\mathbb{S}_5$ (`14` with `A=0`, `8` with `A=B=C=0`, `24` with `E=0`) + full audit of Shah's Theorem 1 (`80` verts, `260` edges, `2,688` chains, `81` monomials, max `73`, `both=0`, `A=B=D=0`).
  - Check 5: AST zero-float self-audit (`float_consts=0, float_calls=0, div_ops=0`), `SHA256-16: 074ad8117d116307`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`lean -DwarningAsError=true lean/ScnpPatternSlides.lean`):**
  - **10/10 theorems** compiled with `EXIT 0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**:
    - `count_t0last_le_one`, `no_dominant_chain_all_r`, `exists_consecutive_ascent`, `explicit_CL_CR_all_r`, `atz_if_direction_all_r` (`[propext, Quot.sound]`);
    - `gap_splitting_preserves_non_scnp` (zero axioms);
    - `cert_1324_4231_baseline`, `cert_refute_open_problem_3_s5`, `cert_refute_pm1_shift_length4`, `cert_shah_thm1_witnesses` (`[propext]`).
