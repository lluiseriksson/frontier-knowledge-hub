# Counting and Concentration on Pseudorandom Hypergraphs (`arXiv:2612.11299`)

- **Cycle:** `#1871` | **Contrib:** `#18382` | **Domain:** `math.CO` (Extremal Combinatorics & Hypergraph Containers)
- **Paper:** *Counting and Concentration on Pseudorandom Hypergraphs*, `arXiv:2612.11299`
- **Python Verifier:** [`verify_pseudorandom_hypergraph_counting.py`](./verify_pseudorandom_hypergraph_counting.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/PseudorandomHypergraphCounting.lean`](./lean/PseudorandomHypergraphCounting.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Hypergraph Container Counting Bound (`Thm. container-counting-intro`):** On $(\varepsilon, \delta)$-pseudorandom $k$-uniform hypergraphs $\mathcal{F} \subseteq X(k)$ over a $d$-partite $\lambda$-product, pattern counts obey $\Pr_{v \sim X(d)}[v \text{ homomorphic to }\mathcal{H}] \le 2 \prod_{I \in \mathcal{H}} (\mu(\mathcal{F}_I) + \delta)$.
2. **Sharp Bipartite Pseudorandomness Threshold (`Thm. prod-thm-graphs`):** Pattern counting holds for $\mathcal{H} \subseteq \binom{[d]}{2}$ whenever $\varepsilon \le \frac{\eta}{d^2}\min_{j \in [d]} \prod_{I \in \mathcal{H}, j \in I} \min\{\mu(\mathcal{F}_I) + \delta, 1\}$.
3. **Exponentially Small $\varepsilon$ & $d \ge 2k^2$ Star Obstruction (`Thm. hypergraph-star-obstruction`):** Exact constructive threshold scaling checks verifying $d \ge 2k^2$ regime separation ($k \ge 3 \implies d \ge 18$) and container-product monotonicity.
