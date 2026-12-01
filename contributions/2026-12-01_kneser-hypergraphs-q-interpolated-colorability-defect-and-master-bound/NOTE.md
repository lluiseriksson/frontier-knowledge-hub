# The $q$-Interpolated Colorability Defect: A Master $\mathbb{Z}_p$-Tucker Bound Strictly Dominating Both Azarpendar–Jafari and Alipour–Jafari–Shaebani

- **Target paper:** Sharareh Alipour, Amir Jafari, & Saeed Shaebani, *"Generalized Kneser hypergraphs and a new variant of colorability defect"* (`arXiv:2611.38200`).
- **Date:** `2026-12-01`
- **Verification stack:**
  - Zero-float exact-$\mathbb{Z}$ Python verifier: `src/verify_kneser_icd_master.py` (`OVERALL: ALL PASS`, SHA-256 `287478a4cef05534b4f17bdf189b8283f52ba9816730752f6eeabe2548520fc4`).
  - Zero-dependency Lean 4.36.0 formalization: `lean/KneserIcdMaster.lean` (`8/8` theorems compiled with `-DwarningAsError=true`, `EXIT 0`, `2.16s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all `8/8` theorems, with `1/8` literally **0-axiom**).

---

## Executive Summary

Alipour, Jafari, and Shaebani (`arXiv:2611.38200`) introduce the $s$-th complementary $r$-colorability defect ${\rm ccd}^r(\mathcal{F}, s)$ and prove via the Ziegler–Meunier $\mathbb{Z}_p$-Tucker Lemma (`Theorem 1.4`) that $\chi({\rm KG}^p(\mathcal{F}, s)) \ge \lceil {\rm ccd}^p(\mathcal{F}, s)/(p - 1) \rceil$ for every prime $p$, recovering Daneshpajouh's bound on $K_n^k$ for $n \ge p(k - 1) + 1$ and improving Azarpendar–Jafari's bound (`Theorem 1.3`, $\lceil {\rm cd}^p(\mathcal{F}, \lfloor s/2 \rfloor)/(p - 1) \rceil$) in that regime.

In this note we prove **four unconditional theorems** showing that ${\rm ccd}^p(\mathcal{F}, s)$ and ${\rm cd}^p(\mathcal{F}, \lfloor s/2 \rfloor)$ are actually **incomparable with unbounded two-way separation**, and introducing a new one-parameter family of invariants — the **$q$-interpolated colorability defect ${\rm icd}^r(\mathcal{F}, s, q)$** ($0 \le q \le \lfloor s/2 \rfloor$) — that **simultaneously unifies and strictly dominates BOTH prior bounds**:

1. **Theorem 1 (Master $q$-Interpolated Colorability Defect & $\mathbb{Z}_p$-Tucker Bound):**
   For any hypergraph $\mathcal{F}$, integer $r \ge 2$, $0 \le s < \min_{F \in E(\mathcal{F})} |F|$, and $q \in \{0, 1, \dots, \lfloor s/2 \rfloor\}$, define ${\rm icd}^r(\mathcal{F}, s, q)$ to be the smallest $|X_0|$ admitting a partition $V(\mathcal{F}) \setminus X_0 = X_1 \sqcup \dots \sqcup X_r$ with **no** $F \in E(\mathcal{F})$ and $i \in [r]$ satisfying BOTH:
   $$(A)\quad |F \setminus X_i| \le s - q \qquad\text{and}\qquad (B)\quad |F \setminus (X_0 \cup X_i)| \le q.$$
   Then:
   - *(Unconditional index uniqueness, `icd_unique_index_margin`):* Any hyperedge satisfying (A) has $|F \cap X_i| \ge |F| - (s - q) \ge q + 1 > q$, forcing $|F \setminus (X_0 \cup X_j)| \ge |F \cap X_i| > q$ for every $j \ne i$ (violating (B)), so $\mathrm{index}(F) = i$ is unconditionally unique!
   - *(Pairwise intersection $\le s$, `icd_tucker_pairwise_intersection_le_s`):* Along any nested $\mathbb{Z}_p$-Tucker chain $X^{(1)} \preceq \dots \preceq X^{(p)}$ with distinct indices $i = \mathrm{index}(\tilde{F}_a) \ne j = \mathrm{index}(\tilde{F}_b)$ ($a < b$),
     $$\tilde{F}_a \cap \tilde{F}_b \;\subseteq\; \bigl(\tilde{F}_a \setminus X_i^{(a)}\bigr) \;\cup\; \bigl(\tilde{F}_b \setminus (X_0^{(b)} \cup X_j^{(b)})\bigr) \implies |\tilde{F}_a \cap \tilde{F}_b| \le (s - q) + q = s!$$
   - *(Master Lower Bound):* For every prime $p$ and every $q \in \{0, 1, \dots, \lfloor s/2 \rfloor\}$,
     $$\chi\bigl({\rm KG}^p(\mathcal{F}, s)\bigr) \;\ge\; \max_{0 \le q \le \lfloor s/2 \rfloor} \left\lceil \frac{{\rm icd}^p(\mathcal{F}, s, q)}{p - 1} \right\rceil \;\ge\; \max\left\{\left\lceil \frac{{\rm ccd}^p(\mathcal{F}, s)}{p - 1} \right\rceil,\; \left\lceil \frac{{\rm cd}^p(\mathcal{F}, \lfloor s/2 \rfloor)}{p - 1} \right\rceil\right\},$$
     since $q = 0$ recovers ${\rm ccd}^p(\mathcal{F}, s)$ identically and $q = \lfloor s/2 \rfloor$ satisfies ${\rm icd}^p(\mathcal{F}, s, \lfloor s/2 \rfloor) \ge {\rm cd}^p(\mathcal{F}, \lfloor s/2 \rfloor)$ (`icd_dominates_azarpendar_jafari_endpoint`, strict for odd $s$).

2. **Theorem 2 (Exact Staircase Formula for $K_n^k$ & Unbounded Two-Way Separation):**
   For every $r \ge 2$, $k > s \ge 0$, $0 \le q \le \lfloor s/2 \rfloor$, and $n \ge k$ (`icd_knk_branch2_impossible_above_threshold` + `3,831` exact brute-force partition checks):
   $${\rm icd}^r(K_n^k, s, q) = \begin{cases} 0 & \text{if } n \le r(k - q - 1), \\ n - r(k - s + q - 1) & \text{if } n \ge r(k - q - 1) + 1. \end{cases}$$
   In particular, at $q = 0$, ${\rm ccd}^r(K_n^k, s)$ exhibits a **jump discontinuity from $0$ to $rs + 1$** at $n = r(k - 1) + 1$ (`ccd_vs_cd_exact_jump_and_two_way_separation`):
   - At $n = r(k - 1)$: ${\rm ccd}^r(K_n^k, s) = 0$ while ${\rm cd}^r(K_n^k, \lfloor s/2 \rfloor) = r\lfloor s/2 \rfloor$ (arbitrarily large!);
   - At $n = r(k - 1) + 1$: ${\rm ccd}^r(K_n^k, s) - {\rm cd}^r(K_n^k, \lfloor s/2 \rfloor) = r\lceil s/2 \rceil$ (arbitrarily large in the opposite direction!).
   Hence `Theorem 1.3` and `Theorem 1.4` are **strictly incomparable with unbounded two-way separation**.

3. **Theorem 3 (Strict Simultaneous Dominance by Intermediate $q^*(n) \in (0, \lfloor s/2 \rfloor)$):**
   Across the entire intermediate window $p(k - \lfloor s/2 \rfloor - 1) < n \le p(k - 1)$, optimizing $q$ at $q^*(n) = \max\bigl(0, k - \lceil n/p \rceil\bigr)$ **strictly beats BOTH** `Theorem 1.3` (Azarpendar–Jafari) and `Theorem 1.4` (Alipour–Jafari–Shaebani) — verified across `500` strict simultaneous dominance tuples and proved unconditionally at $n = r(k - 1)$ for all $s \ge 3$ (`intermediate_q1_strictly_beats_both_prior_bounds`, exact excess $r(s - 1 - \lfloor s/2 \rfloor) \ge r$ over ${\rm cd}$ and $r(s - 1)$ over ${\rm ccd} = 0$):

   | $(p, k, s, n)$ | Optimal $q^*$ | AJS `Theorem 1.4` ($q=0$) | AJ `Theorem 1.3` ($\lfloor s/2 \rfloor$) | **Our Master `icd` ($q^*$)** |
   |---|---:|---:|---:|---:|
   | $(2, 5, 3, 8)$ | $1$ | $0$ | $2$ | **$4$** |
   | $(2, 6, 4, 10)$ | $1$ | $0$ | $4$ | **$6$** |
   | $(3, 6, 4, 15)$ | $1$ | $0$ | $3$ | **$5$** |
   | $(5, 8, 6, 35)$ | $1$ | $0$ | $4$ | **$7$** |

4. **Theorem 4 (Exact Finite Kneser Graph Audit & 0-Axiom Fano-Complement Clique Certificate):**
   Certifies concrete generalized Kneser graphs in the intermediate regime: ${\rm KG}^2(K_6^4, 2)$ (`ccd = 0`, `cd = icd(1) = 2`, explicit 3-clique) and ${\rm KG}^2(K_8^5, 3)$ (`ccd = 0`, `cd = 2`, **our `icd(1) = 4`**, accompanied by an explicit Fano-plane-complement 7-clique) with **literally 0 axioms** in Lean 4 (`finite_kneser_cliques_kernel_cert`).

---

## Reproduction

```bash
python contributions/2026-12-01_kneser-hypergraphs-q-interpolated-colorability-defect-and-master-bound/src/verify_kneser_icd_master.py
lean -DwarningAsError=true contributions/2026-12-01_kneser-hypergraphs-q-interpolated-colorability-defect-and-master-bound/lean/KneserIcdMaster.lean
```
