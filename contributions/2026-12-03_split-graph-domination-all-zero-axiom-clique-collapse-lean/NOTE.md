# Domination & Variants on Split Graphs: All-Zero-Axiom [] Lean 4 Universal Collapse gamma = gamma_c = gamma_cl & gamma_t = max(2, gamma) + 40-Graph Brute-Force Audit

- **Original Paper:** Suchanda Roy & Ramesh Hariharasubramanian, [arXiv:2612.03983](https://arxiv.org/abs/2612.03983)
- **Date (UTC):** 2026-12-03T05:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6eceff0a458ce83c`), Lean 4.36.0 `3/3` (**ALL 3 axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_split_graph_domination.py`](src/verify_split_graph_domination.py), [`lean/SplitGraphDomination.lean`](lean/SplitGraphDomination.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Suchanda Roy and Ramesh Hariharasubramanian ([arXiv:2612.03983](https://arxiv.org/abs/2612.03983), *Dominating Set Problem and its Variants on Split and Well-Partitioned Chordal Graphs*) study the domination number `gamma(G)` and its variants — total, connected, clique, outer-connected, and total outer-connected domination — on split graphs and well-partitioned chordal graphs.

## Our Verified Contribution

1. **ALL-ZERO-AXIOM `[]` Universal Connected Split-Graph Domination Collapse `gamma = gamma_c = gamma_cl` & `gamma_t = max(2, gamma)` (Lean 4 `3/3`, ALL 3 axiom-free `[]`, `0 Classical.choice`):** Proves constructively with **ZERO axioms (`[]`)** for EVERY connected split graph `G = (K U I, E)`: (a) universal closed-neighborhood dominance `N[v] <= N[u]` for EVERY `v in I` and EVERY neighbor `u in K` of `v`; (b) projecting ANY dominating set `D` into `K` via `v |-> rep(v)` produces a clique (hence connected AND clique!) dominating set `D' <= K` with `|D'| <= |D|` — proving `gamma(G) = gamma_c(G) = gamma_cl(G)` universally; and (c) any dominating set `D' <= K` with `|D'| >= 2` is automatically a total dominating set (proving `gamma_t(G) = max(2, gamma(G))` whenever `|K| >= 2`)!
2. **40-Graph Exact Brute-Force Split-Graph Domination Audit (Python `0/0/0`):** Computes exact `gamma, gamma_c, gamma_cl, gamma_t` across all `2^|V|` subsets on 40 connected split graphs (`|K|, |I| in [2, 5]`), confirming `gamma == gamma_c == gamma_cl` and `gamma_t == max(2, gamma)` on 40/40 graphs.
