# arXiv:2612.06462 (`cs.DS`) — Non-Clairvoyant Scheduling with Lossy Preemption

- **Title:** Non-Clairvoyant Scheduling with Lossy Preemption
- **Authors:** Sven Jäger, Max Klimm (TU Berlin), Maximilian Schicker (Zuse Institute Berlin), Philipp Warode (Humboldt-Universität zu Berlin)
- **arXiv ID:** `2612.06462`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Lossy Preemption Model ($\gamma \in [0,1]$):** Resuming a preempted job with accumulated progress $Y$ incurs re-familiarization delay $(1-\gamma)Y$, interpolating between kill-and-restart ($\gamma=0$) and classical lossless preemption ($\gamma=1$).
2. **Exact $k$-Norm Competitive Lower Bound (`thm:lower_bound`):** Every deterministic non-clairvoyant algorithm has competitive ratio at least $\alpha^{1/k}$ where $\alpha = (k+1)\int_0^1 (1+(1-\gamma)\xi)^k\,d\xi = \frac{(2-\gamma)^{k+1}-1}{1-\gamma}$ for $\gamma < 1$ and $k+1$ for $\gamma = 1$, simplifying to $3-\gamma$ for total completion time ($k=1$) and converging from above to $2-\gamma$ as $k \to \infty$.
3. **Deterministic $b$-Scaling & Round-Robin Optimality (`thm:det-k-norm`, `thm:round-robin`):** Deterministic $b$-scaling achieves $\frac{b(b-\gamma)}{b-1}(k+1)^{1/k}$, optimized at $b = 1 + \sqrt{1-\gamma}$ to $(2 - \gamma + 2\sqrt{1-\gamma})(k+1)^{1/k}$. At $\gamma=1$, weighted round-robin hits $(k+1)^{1/k}$, matching the lower bound identically.

## Verification Artifacts
- Exact Python verifier: `verify_nonclairvoyant_scheduling_lossy_preemption.py` (pure stdlib `Fraction` verification of exact polynomial equivalence $(1-\gamma)\alpha(k,\gamma) = (2-\gamma)^{k+1}-1$, Gauss–Legendre/binomial integral expansion $\sum_{j=0}^k \binom{k}{j}(1-\gamma)^j \frac{k+1}{j+1}$, $k=1$ identity $\alpha=3-\gamma$, and rational $b$-scaling optimum $(2-\gamma+2\sqrt{1-\gamma})$ whenever $1-\gamma = q^2 \in \mathbb{Q}^2$).
- Formal Lean 4.36.0 module: `lean/NonclairvoyantLossyPreemption.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
