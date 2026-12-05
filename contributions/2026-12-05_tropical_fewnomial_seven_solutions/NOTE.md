# Cycle #448 — *Constructing polynomial systems with many positive solutions using tropical geometry* (`arXiv:1703.02272`)

- **Author:** Boulos El Hilany (Eberhard Karls Universität Tübingen)
- **Domain:** `math.AG` / `math.CO`
- **OV Check:** `OV=0` (staged `..\papers\1703_02272\ConstructingSystems_Boulos.tex`)

## Core Technical Results Audited & Verified (`Z` & `Q`, zero floats)
1. **Combinatorial Support Bounds & 6-Solution Transversal Construction (`Prop:Intro`, Sec. 3):**
   - Verified the Minkowski-sum pair bounds $|\mathcal{W}_1 + \mathcal{W}_2| \le 12$ ($|\mathcal{W}_1|=3, |\mathcal{W}_2|=5$) and $13$ ($|\mathcal{W}_1|=|\mathcal{W}_2|=4$), and solved exact tropical curve intersections over $\mathbb{Q}^2$ for system Eq. `(n=k=2(3))`.
2. **Non-Transversal 7-Positive-Solution System (`Th:Main`, Sec. 4.2):**
   - Verified exact reduced exponents from $m_1=6, (m_2,n_2)=(3,6), (m_3,n_3)=(-14,7), (m_4,n_4)=(-12,9)$: $k_3 = -35/12$, $k_4 = -11/4$, $l_3 = 1/6$, $l_4 = 1/2$, gaps $k_4 - k_3 = 1/6$, $l_4 - l_3 = 1/3$, and ray ordering determinants $-105 < -99 < 0$.
   - Verified P.-J. Spaenlehauer's 50-digit rational constant approximates $(44/31)^{5/6}$ to $|C^6 - (44/31)^5| < 10^{-48}$ over exact $\mathbb{Q}$.
   - **Computer-assisted Poincaré–Miranda proof over pure $\mathbb{Q}$:** Refined all 7 positive solutions at $t=10^{-5}, \gamma_0=7, \alpha=1$ and verified strict opposite-sign interval bounds on all 4 edges of 7 pairwise disjoint Newton-aligned parallelograms inside $\mathbb{Q}_{>0}^2$.

## Verification Summary
- Pure-stdlib zero-float verifier: `verify_tropical_fewnomial_seven_solutions.py` (`python -W error`, `OVERALL: ALL PASS`)
- Lean 4.36.0 formalization: `TropicalFewnomialSevenSolutions.lean` (20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
