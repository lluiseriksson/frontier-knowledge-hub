# Cycle #1391 — The $k$-Hop Relative Neighborhood Graph

- **Source:** [arXiv:2612.07729](https://arxiv.org/abs/2612.07729) (`cs.CG`)
- **Authors:** Kevin Buchin, Panos Giannopoulos, Joachim Gudmundsson, Antonia Kalb, Kristin Knorr, Mark Joachim Krallmann
- **Scope:** Exact squared-integer and rational (`fractions.Fraction`) verification across integer/rational planar point configurations of the nested $k$-hop relative neighborhood graph hierarchy $\mathrm{EMST}(S) = (n-1)\text{-hRNG}(S) \subseteq \dots \subseteq 3\text{-hRNG}(S) \subseteq 2\text{-hRNG}(S) = \mathrm{RNG}(S)$, Fact `fact:lp-vs-l2` norm equivalence bounds ($d_\infty^2 \le d_2^2 \le d_1^2 \le 2 d_\infty^2$, $d_1^2 \le 2 d_2^2$), Kanj–Perković–Xia length factor $1 + 2/(\lceil k/2\rceil - 1)$, grid candidate pruning (`sec:candidates`), and 1D Vietoris–Rips persistence death-to-birth threshold witnesses ($d^2/b^2 \ge 2$ for $3$-hRNG and $d/b > m$ for $(3m-1)$-hRNG), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact squared integer/`Fraction`): [`verify_k_hop_relative_neighborhood_graph.py`](verify_k_hop_relative_neighborhood_graph.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`KHopRelativeNeighborhoodGraph.lean`](lean/KHopRelativeNeighborhoodGraph.lean)
