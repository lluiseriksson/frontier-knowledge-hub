# Consensus Clustering: Online and Fully Dynamic (`arXiv:2612.11343`)

- **Cycle:** `#1846` | **Contrib:** `#18357` | **Domain:** `cs.DS` (Data Structures & Algorithms)
- **Paper:** *Consensus Clustering: Online and Fully Dynamic*, `arXiv:2612.11343`
- **Python Verifier:** [`verify_consensus_clustering_online_dynamic.py`](./verify_consensus_clustering_online_dynamic.py) (`python -W error`, zero-float exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/ConsensusClusteringOnlineDynamic.lean`](./lean/ConsensusClusteringOnlineDynamic.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Single-Copy Approximation & Rebuild Extension (`(\alpha + \tau) OPT_t`):** With $0 < \tau < 1$ and $\alpha \ge 1$, the online procedure maintains $f_t(\mathcal{C}_t) \le (\alpha + \tau)\mathrm{OPT}_t$ and the strict-majority extension between rebuilds satisfies $f_t(\mathcal{C}_t) - f_s(\mathcal{C}_s) \le 9k(B_t - B_s)$.
2. **Cluster List Preparation Invariant (`7/8` Average Disagreement):** Any sampled clustering of $V_s$ transforms in $O(ks)$ expected time without increasing sampled cost so each label list occurs in at most one cluster and $\frac{1}{|C \setminus C_\ell|} \sum_{w \in C \setminus C_\ell} d_{\ell w} \le \frac{7}{8}$.
3. **High-Probability Online Selection Guarantee:** With success probability at least $1 - 5\zeta/8$, the online algorithm achieves $f_t \le (\gamma + 25\delta)\mathrm{OPT}_t$ at every arrival $t$ with bounded vertex recourse.
