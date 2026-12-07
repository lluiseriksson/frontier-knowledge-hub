# arXiv:2612.06893 (`cs.DS`) — Almost Tight Bound for Weighted $k$-Set Packing

- **Title:** Almost Tight Bound for Weighted $k$-Set Packing
- **Authors:** Mengyuan Hu, Jiaxuan Ma, Jiajing Wu, An Zhang, Yong Chen (Hangzhou Dianzi University)
- **arXiv ID:** `2612.06893`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Deterministic $((1/4+\varepsilon)k+L)$-Approximation (`thm02`):** For any fixed $\varepsilon>0$ and weighted $k$-set packing with $k$ as part of the input, rounding a local configuration LP (with neighborhood subset size capped at a constant $L(\varepsilon)$) yields a deterministic $( (1/4+\varepsilon)k + L )$-approximation using $n^{O_\varepsilon(1)}$ operations (exponent independent of $k$), extending equally to $K_{1,k+1}$-free graphs (`graphcorollary`).
2. **Closed-Neighborhood Bound & Small-Rank Greedy Packing (`lem04`, `lem06`):** Every independent set intersects any closed neighborhood $N[j]$ in at most $K = \min\{n, \max_i |C_i|\} \le k$ vertices because intersections $C_i \cap C_j$ are pairwise disjoint nonempty subsets of $C_j$. Repeatedly picking max-weight vertices and deleting $N[j]$ achieves $\mathrm{OPT} \le K \cdot w(I_g)$, while the greedy singleton-vs-$k$-set example exhibits ratio $k/w_1 \to k$.
3. **Asymptotic Tightness Against Hardness (`thm26`, `sec:contributions`):** Under $\mathrm{NP} \ne \mathrm{ZPP}$ (resp. $\mathrm{NP} \ne \mathrm{RP}$), no deterministic (resp. randomized $2/3$-success) poly-time algorithm achieves a $(1-\varepsilon_h)k/4$-approximation even for unweighted $k$-dimensional matching; under $\mathrm{P} \ne \mathrm{NP}$, deterministic $(1-\varepsilon_h)k/8$-approximation is ruled out.

## Verification Artifacts
- Exact Python verifier: `verify_weighted_k_set_packing_tight_bound.py` (pure stdlib `Fraction` verification of closed-neighborhood bound $|H \cap N[j]| \le K$, greedy $\mathrm{OPT} \le K \cdot w(I_g)$ simulation on weighted conflict graphs, $k/w_1$ tightness instance, downward closure of configuration LP marginals, and prime-padding $k - 4p$ ratio check).
- Formal Lean 4.36.0 module: `lean/WeightedKSetPackingTight.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
