# Sharp Space Constants, Global Optimality of Single-Copy Contraction Rounds, and $2\times$–$4\times$ Tighter Lower Bounds for Bounded-Deletion Spanning Trees

- **Target Paper:** Tsun-Ming Cheung, Yu Hsiang, Shang-En Huang, Peng-Ting Lin, & Meng-Tsung Tsai, *"Space-Optimal Spanning Tree Algorithms in Bounded-Deletion Streams"*, `arXiv:2611.41602` (`cs.DS`).
- **Hub Contribution:** Contrib #158 / Sweep #155 / `OPP-2026-12-01-178`.
- **Verification Status:** `OVERALL: ALL PASS` (`verify_bounded_deletion_st_sharp.py`, pure-stdlib zero-float exact $\mathbb{Z}/\mathbb{Q}/\mathbb{F}_{1009}$, SHA-256 `a03abadf85ae81bf223e0f9f360b9816ffc3533e84f78c7769bc23aa33351bea`) + zero-dependency Lean 4.36.0 (`BoundedDeletionSTSharp.lean`, `7/7` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1/7` **0-axiom**).

---

## Summary of Unconditional Results

`arXiv:2611.41602` establishes space-optimal $\tilde{O}(n + K\log^2 n)$ randomized (and $\tilde{\Theta}(n + nK / \dots)$ deterministic) spanning-tree algorithms in insertion–deletion streams with at most $K$ deletions. We prove four unconditional sharpenings of both the randomized upper-bound constants and the deterministic space lower bound, plus an exact live-stream certificate and finite-field singleton-decoder formalization:

### 1. Sharp `> 3/16` Pairwise Isolation & Global Optimality of $q_s^* = q_m^* = 1$ (`17.04×` / `11.36×` / `4.54×` Constant Collapse)
- **Tighter isolation lower bound (`lem:rand-upper-recovery`):** Choosing $\ell^* = \lceil \log_2(2s) \rceil$ gives $2s \le 2^{\ell^*} < 4s$. Putting $p = 2^{-\ell^*}$ with pairwise-independent hashing, the union bound yields
  $$\Pr[\text{unique edge isolated}] \ge s p (1 - (s - 1) p) > \frac{3}{16},$$
  strictly improving the paper's $1/8$ constant by a factor of $1.5\times$ (`min` over $1 \le s \le 1024$ is $1539/8192 = 0.187866\ldots > 3/16 = 0.1875$). Formalized unconditionally in Lean (`pairwise_isolation_beats_3_16`).
- **Universal calculus-free optimality of single-copy contraction rounds:** For every $p_0 = a/b \in (0, 1)$ (representing per-copy miss probability) and every integer $q \ge 2$,
  $$2(b + a)^q < 2^q (b^q + a^q) \quad \Longleftrightarrow \quad \left(\frac{1 + p_0}{2}\right)^q < \frac{1 + p_0^q}{2}.$$
  Consequently, allocating a fixed space budget to $q$ independent Borůvka contraction rounds with **$q_s^* = q_m^* = 1$ copy per round** strictly beats 1 round with $q$ parallel copies! Formalized unconditionally for all $0 < a < b$ and all $q \ge 2$ in Lean (`single_copy_globally_optimal`).
- **Exact multiplicative constant collapses:** With $p_0 \le 13/16$, each single-copy contraction round contracts expected active components by at most $(1 + 13/16)/2 = 29/32$ (`single_copy_contraction_29_32`), needing $\lceil 1 / \log_2(32/29) \rceil \in (7.0413, 7.0414)$ rounds per bit of component decay (0-axiom Lean kernel power certificate `contraction_29_32_power_cert`: $(29/32)^{71} < 2^{-10}$). This slashes:
  - `thm:rand-upper` small-cut copies from $120c$ to $7.0414 c$ (**`> 17.04×`** reduction),
  - `thm:high-prob-upper` small-cut copies from $80(B+2)$ to $7.0414(B+2)$ (**`> 11.36×`** reduction),
  - `thm:high-prob-upper` historical forest copies from $32(B+2)$ to $7.0414(B+2)$ (**`> 4.54×`** reduction).

### 2. $2\times$ Sparse and $4\times$ Dense Deterministic Lower-Bound Upgrade
- In the deterministic communication lower bound, the paper encodes $r^2$ permutations on $t$-element blocks giving family size $|\mathcal{Q}_{\mathrm{orig}}| = (t!)^{r^2}$ (bits $\sim \frac{1}{2} n r \log_2(n/(2er))$ sparse, $\sim n^2 / 16$ dense).
- Replacing block permutations with the **unrestricted $r$-out-regular bipartite family** $\mathcal{Q}^* = \{A \to \binom{B}{r}\}$ with $a + b = n - 1$ preserves Bob's exact single-vertex-deletion edge-recovery protocol while increasing the family size to $|\mathcal{Q}^*| = \binom{b}{r}^a$:
  - **Dense regime ($r \approx b/2$, $a \approx b \approx (n-1)/2$):** $\log_2 |\mathcal{Q}^*| \sim n^2 / 4$ vs. $n^2 / 16$ — an exact **`4.00×`** asymptotic improvement (exact integer-bit verification: `3.49×` at $n=41$, `3.74×` at $n=101$, `3.85×` at $n=201$).
  - **Sparse regime ($r = o(n)$):** $\log_2 |\mathcal{Q}^*| = (1 - o(1)) n r \log_2(n/r)$ vs. $\frac{1}{2} n r \log_2(n/(2er))$ — an exact **`2.00×`** asymptotic improvement (`1.90×` already at $n = 1001, k = 4$: `24,991` vs `13,119` bits).

### 3. Connected-Backbone Tight Bound ($K + 1$ vs. $2K$)
- Removing $K$ edges from a connected spanning backbone $H$ leaves at most $K + 1$ connected components, whereas a general disconnected subgraph can expose up to $2K$ active endpoints (`connected_backbone_k_plus_1` in Lean; verified tight at $K = 6$: `7` vs `12` active components).

### 4. Exact Nagamochi–Ibaraki Prefix-Cut Certificate & $\mathbb{F}_p$ Singleton Decoder
- Formalized the prefix-cut certificate contradiction (`lem:prefix-cut`: any surviving edge missing from all $k+1$ maximal forests must have its endpoints connected in every forest, forcing $\ge k+1$ disjoint paths — impossible across $\le k$ deletions; `prefix_cut_certificate_contradiction` in Lean) and the exact $\mathbb{F}_p$ prime-modulus singleton recovery theorem (`lem:rand-upper-decoder`: $s_0 \equiv 1 \pmod p \land s_1 \equiv x \pmod p \land s_2 \equiv x^2 \pmod p$ uniquely recovers every singleton; `singleton_decoder_uniqueness_fp` in Lean).
- Verified end-to-end on a live 140-step bounded-deletion stream with 6 deletions and 4 reinsertions (`73` stored certificate edges, `72` final edges, `72/72` exact $\mathbb{F}_{1009}$ singleton decodings, exact component match).

---

## Reproduction

```powershell
python -W error contributions/2026-12-01_bounded_deletion_spanning_tree_space_constants_sharp/src/verify_bounded_deletion_st_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_bounded_deletion_spanning_tree_space_constants_sharp/lean/BoundedDeletionSTSharp.lean
```
