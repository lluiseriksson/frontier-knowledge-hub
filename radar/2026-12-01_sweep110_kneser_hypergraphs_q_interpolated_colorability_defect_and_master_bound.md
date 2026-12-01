# Radar Sweep #110 — `arXiv:2611.38200` (Alipour, Jafari, & Shaebani, Generalized Kneser Hypergraphs and a New Variant of Colorability Defect)

- **Date:** `2026-12-01`
- **Source:** Sharareh Alipour, Amir Jafari, & Saeed Shaebani, *"Generalized Kneser hypergraphs and a new variant of colorability defect"* (`arXiv:2611.38200`, `math.CO`)
- **Contribution:** **Contribution #123** — [`contributions/2026-12-01_kneser-hypergraphs-q-interpolated-colorability-defect-and-master-bound/NOTE.md`](../contributions/2026-12-01_kneser-hypergraphs-q-interpolated-colorability-defect-and-master-bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-132`
- **Status:** `completed_verified` (`OVERALL: ALL PASS` exact-$\mathbb{Z}$ SHA-256 `287478a4cef05534` + Lean 4.36.0 `8/8` theorems, `1/8` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

## Key Sharpenings & Verified Results

1. **Master $q$-Interpolated Colorability Defect ${\rm icd}^r(\mathcal{F}, s, q)$ ($0 \le q \le \lfloor s/2 \rfloor$):** Forbids $|F \setminus X_i| \le s - q$ AND $|F \setminus (X_0 \cup X_i)| \le q$, preserving unconditional index uniqueness ($|F \cap X_i| > q$) and $\mathbb{Z}_p$-Tucker pairwise intersection $\le (s - q) + q = s$. Proves $\chi({\rm KG}^p(\mathcal{F}, s)) \ge \max_{0 \le q \le \lfloor s/2 \rfloor} \lceil {\rm icd}^p(\mathcal{F}, s, q)/(p - 1) \rceil$, simultaneously unifying and dominating BOTH `Theorem 1.3` (Azarpendar–Jafari, $q = \lfloor s/2 \rfloor$) and `Theorem 1.4` (Alipour–Jafari–Shaebani, $q = 0$).
2. **Exact Staircase Formula & Unbounded Two-Way Separation:** Proves ${\rm icd}^r(K_n^k, s, q) = 0$ for $n \le r(k - q - 1)$ and $n - r(k - s + q - 1)$ for $n \ge r(k - q - 1) + 1$ (`3,831` brute-force checks), showing ${\rm ccd}^r(K_n^k, s)$ jumps from $0$ to $rs + 1$ at $n = r(k - 1) + 1$ and establishing unbounded two-way incomparability between `Theorem 1.3` and `Theorem 1.4`.
3. **Strict Simultaneous Dominance of Intermediate $q^*(n) = \max(0, k - \lceil n/p \rceil)$:** Strictly beats BOTH prior bounds across `500` intermediate instances (e.g., $(2, 6, 4, 10)$: `ccd=0`, `cd=4`, **`icd(q=1)=6`**; $(3, 6, 4, 15)$: `ccd=0`, `cd=3`, **`icd(q=1)=5`**; $(5, 8, 6, 35)$: `ccd=0`, `cd=4`, **`icd(q=1)=7`**).
4. **0-Axiom Finite Kneser Clique Certificates:** Certifies the 3-clique in ${\rm KG}^2(K_6^4, 2)$ and the Fano-complement 7-clique in ${\rm KG}^2(K_8^5, 3)$ (`ccd=0, cd=2, icd(1)=4`) with **0 axioms** in Lean 4.
