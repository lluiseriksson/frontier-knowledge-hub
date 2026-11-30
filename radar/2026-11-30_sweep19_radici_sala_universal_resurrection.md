# Frontier Radar Sweep #19 — Radici–Sala (`arXiv:2609.07769v2`) Universal $(q, d)$ Phase Diagram & Higher-Degree Resurrection

- **Sweep Date:** 2026-11-30 (MSI `knowledge-scout`, 24/7 `/goal` cycle)
- **Target Audited:** `OPP-2026-11-30-19` queued target `kolinhuang0427/open-math-results/targets/radici-2609.07769-open` + E. Radici & M. Sala, `arXiv:2609.07769v2` (*Zero-solutions vs. unique-solutions of polynomial systems over finite fields*, §7 `thm:main` & §9 `sec:open`).
- **Outcome:** **BUILT Contribution #25 (`OPP-2026-11-30-33`)** — complete universal $(q, d)$ phase diagram across ALL prime powers $q \ge 2$ and ALL degrees $d \ge 2$, overturning Radici–Sala §9's large-field failure heuristic for every degree $d \ge 3$.

---

## 1. Forensic Audit of Upstream Work (Zero Duplication)

- **Radici–Sala (`arXiv:2609.07769v2`):** Proved $\alpha_1(2, n, d) > \alpha_0(2, n, d)$ for all $n, d \ge 2$ and conjectured in §9 that $\alpha_1 > \alpha_0$ should fail for large finite fields $q$.
- **Kolin Huang (`radici-2609.07769-open`):** Unconditionally settled $q \in \{3, 4, 5\}$ across all $n \ge 2, 2 \le d \le n(q-1)$ via the simplicial port-split identity and a normalized $q$-ary MacWilliams bound, and added a 1-paragraph remark proving $\alpha_1(q, n, 2) < \alpha_0(q, n, 2)$ for $q \ge 7$ and large $n$ via a coarse upper bound $\le -\frac{13}{72} + O_q(1/N)$.
- **Remaining Open Frontier Gap Identified:**
  1. What is the **exact** asymptotic limit of $\frac{\alpha_1(q, n, 2) - \alpha_0(q, n, 2)}{q^{n(D-1)}}$ for arbitrary prime powers $q \ge 2$?
  2. Does $\alpha_1(q, n, d) > \alpha_0(q, n, d)$ **fail** for large $q \ge 7$ at higher degrees $d \ge 3$ (as §9's heuristic suggested), or does it **resurrect** for every $d \ge 3$?
  3. What is the universal structural geometry of low-weight codewords in $\mathrm{GRM}_q(d, n)^\perp$ across arbitrary $(q, d, w)$ (replacing Kolin's case-by-case Lemma 1 and computer check $A_6 = A_7 = 0$ at $q = 5, d = 3$)?

## 2. Original Breakthrough Built in Contribution #25 (`OPP-2026-11-30-33`)

Location: `contributions/2026-11-30_radici-sala-universal-degree-resurrection/`

1. **Sharp Halved Affine-Dimension Ceiling (Theorem 1):** Every nonzero codeword $c \in \mathrm{GRM}_q(d, n)^\perp$ ($q \ge 2, n \ge 1, d \ge 2$) satisfies $\dim \operatorname{aff}(\operatorname{supp}(c)) \le \lfloor (|\operatorname{supp}(c)| - d)/2 \rfloor$ (sharp on $q=2, d=2, w=8$ and $d=2, w \le 7$).
2. **Universal $(2d+1)$-Collinearity & MDS Weight Enumerator (Theorem 2):** Every nonzero codeword of weight $w \le 2d + 1$ is collinear (via a universal greedy multipartite matching step on rays through $a \in S$), giving $A_w = A_w^{\mathrm{MDS}}(q, d)\Lambda_q(n)$ for all $d+2 \le w \le 2d+1$ and proving $\mu_3 = \mu_5 = \mu_6 = 0$ for $d = 3$ across ALL $q \ge 2$.
3. **Exact Universal Quadratic Phase Transition (Theorem 3):** $\lim_{n\to\infty}\frac{\alpha_1(q,n,2)-\alpha_0(q,n,2)}{q^{n(D-1)}} = e^{-1}\frac{-q^2 + 7q - 8}{2(q-1)}$ for ALL $q \ge 2$ (strictly positive iff $q \in \{2,3,4,5\}$, strictly negative for all $q \ge 7$).
4. **Universal Higher-Degree Resurrection (Theorem 4):** For EVERY prime power $q \ge 2$ and EVERY fixed $d \ge 3$, $\lim_{n\to\infty}\frac{\alpha_1(q,n,d)-\alpha_0(q,n,d)}{q^{n(D-1)}} = +e^{-1} > 0$, and for every fixed $q \ge 2$ there is an explicit $n_0(q)$ certifying $\alpha_1 > \alpha_0$ simultaneously for ALL $n \ge n_0(q)$ and ALL $3 \le d \le n(q-1)$ via Kasami–Lin–Peterson $q$-independence $(q-1)Y_{\max} = d - 1$.
5. **Explicit Zero-Float Large-Field Certifications (Theorem 5):**
   - ALL $3 \le d \le n(q-1)$ and ALL $n \ge 4$ for **$q \in \{7, 8, 9, 11, 13\}$** (worst error $0.171112 < \frac{11}{30}$);
   - Cubic $d = 3$ for ALL $n \ge 3$ across **all 19 prime powers $7 \le q \le 49$** (max error $0.135558 < \text{floor}$);
   - Bonus: $q = 7, d \ge 6$ already holds for ALL $n \ge 3$ (error $0.028699 < \frac{11}{30}$).

## 3. Verification Status

- **Python (`verify_radici_universal_resurrection.py`):** `OVERALL: ALL PASS` (`python -W error`, AST zero-float `0/0/0`, SHA-256 `c009f94a260c4f1f`).
- **Lean 4.36.0 (`RadiciSalaUniversalDichotomy.lean`):** `EXIT 0` (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, 11 theorems).

## 4. Next Queued Targets (Sweeps #20–#22)

1. `OPP-2026-11-30-19` remaining link `hexagonmath.org/2611.01223v1` (Sun's Conjecture primitive-product circular permutations over $\mathbb{F}_q$ — already downloaded in `arxiv_tmp/hex_2611.01223v1/`).
2. `no-way-labs/minimum-state-product` (Dijkstra self-stabilizing token ring minimum state product — already downloaded in `arxiv_tmp/minimum_state_product/`).
3. `OPP-2026-11-30-19` remaining link `hexagonmath.org/2611.01273v1` (De Rham–Betti groups of abelian CM varieties — already downloaded in `arxiv_tmp/hex_2611.01273v1/`).
4. `OPP-2026-11-29-07` Q1 ($t$-wise independent robust sunflowers, `arXiv:2611.23109`).
