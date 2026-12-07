# arXiv:2612.06725 (`cs.CC`) — Exponential Lower Bounds for Non-Commutative Circuits

- **Title:** Exponential Lower Bounds for Non-Commutative Circuits
- **Author:** Ran Raz (Department of Computer Science, Princeton University)
- **arXiv ID:** `2612.06725`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Interval Gate-Ordering Transform (`lemma:ordering`, `lemma:ordering-gates`):** Any non-commutative circuit $\Phi$ of size $s$ over partitioned binary-pair variables $X_1 \sqcup \dots \sqcup X_n$ computing an ordered polynomial $P \in \mathbb{F}\langle X \rangle$ converts to an ordered circuit $\Phi'$ of size $O(n^3 s)$ by introducing gates $(v, I)$ for every interval $I \subseteq [n]$ ($\binom{n+1}{2} + 1$ intervals including $\emptyset$), where a product gate at $[i,j]$ expands over $|I|+1$ cut points $k \in \{i-1,\dots,j\}$.
2. **One-Wire Rank Decomposition & Balanced Cut Theorem (`lemma:one-wire`, `theorem:structural`):** For $n \ge 3$ and an ordered circuit $\Phi$ of size $s$, walking from the output gate along nonzero sum children and larger-interval product children locates a gate $v$ whose interval satisfies $\frac{n}{3} \le |I_v| < \frac{2n}{3}$. Detaching $v$ decomposes $f_P = \sum_{i=1}^s f_i \otimes g_i$ into $s$ rank-$1$ tensor products along balanced cuts $J_i$.
3. **Explicit $2^{\Omega(n)}$ Lower Bounds:** Using Euclidean-price / spectral-width machinery (`def:ep-compatible`) applied to this rank-$s$ tensor decomposition yields size lower bounds $\ge 2^{\Omega(n)}$ for an explicit $n$-variate degree-$n$ polynomial, the $n \times n$ non-commutative permanent and determinant over every field, and arithmetic circuits over free non-commutative rings.

## Verification Artifacts
- Exact Python verifier: `verify_noncommutative_circuit_exp_lower_bound.py` (pure stdlib zero-float verification of interval count $\binom{n+1}{2}+1$, gate expansion count per product/sum gate, balanced $\frac{n}{3} \le |I| < \frac{2n}{3}$ greedy walk invariant for $n=3..40$, and $n=4$ ordered polynomial coefficient tensor check).
- Formal Lean 4.36.0 module: `lean/NoncommutativeCircuitExpLB.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
