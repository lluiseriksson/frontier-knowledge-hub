# Cycle #2014 — Entropy Coverage Majorants & Streaming Submodular Matroids (`arXiv:2612.11684`)

- **Paper:** MohammadTaghi Hajiaghayi, Danny Mittal, Morteza Monemizadeh, *Near-Optimal Streaming Submodular Maximization over Matroids*, [`arXiv:2612.11684`](https://arxiv.org/abs/2612.11684) (`cs.DS`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_submodular_matroid_coverage_majorant.py`](./verify_submodular_matroid_coverage_majorant.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/SubmodularMatroidCoverageMajorant.lean`](./lean/SubmodularMatroidCoverageMajorant.lean)

## Verified Core Results
1. **Entropy Coverage Majorant & Conjugate Minimization (`lem:majorant`):** Defining $I(b) = 1 - b + b \ln b \ge 0$ ($I(0) = 1$, $I(1) = 0$), exact convexity tangent gives $1 - \prod_{i=1}^N (1+z_i)^{-1} \le 1 - e^{-\Lambda} \le I(b) + b\,\Lambda$ ($\Lambda = \sum z_i \ge 0$), likelihood-ratio identity $\mathbb{E}[I(t\mathsf{L})] = I(t) + t\,\mathcal{K}$, and conjugate minimum $\min_{t>0} (I(t) + t\Xi) = 1 - e^{-\Xi}$.
2. **Diminishing-Returns Submodular Coverage & Matroid Rank Exchange (`sec:prelim`):** Finite feature coverage $f(A) = |\bigcup_{u\in A} C_u|$ satisfies $f(\varnothing)=0$, monotonicity, submodularity $f(u\mid A) \ge f(u\mid B)$ ($A \subseteq B$), and uniform/graphic matroid basis rank conservation.
