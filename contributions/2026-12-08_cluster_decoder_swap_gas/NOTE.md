# arXiv:2612.06400 — Cluster Decoders Part I: Near-Optimality on the Surface Code

- **Author:** Nicholas Agia
- **arXiv:** `2612.06400`
- **Contribution ID:** `2026-12-08_cluster_decoder_swap_gas`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact linked-cluster syndrome partition expansion (`eq:expansion`, `eq:cumulants`): on a concrete $4$-detector, $7$-fault hypergraph detector error model over $\mathbb Q$ with nontrivial logical vacuum loop ($\mathbf{Z}(\varnothing) = Z_0(\varnothing) + Z_1(\varnothing)\mathbf{g}$ invertible in the $\mathbb Z_2$ group algebra), proving identically across all $2^4 = 16$ syndromes $S$ that $\mathbf{Z}(S) / \mathbf{Z}(\varnothing) = \sum_{P \in \Pi(S)} \prod_{B\in P} \mathbf{c}(B)$.
2. Exact Möbius inversion cumulant formulas through $|B| = 4$ (`eq:cumulants`, Bell numbers $B_1=1, B_2=2, B_3=5, B_4=15$) and Mayer inclusion/exclusion Ursell cluster verification (`eq:mayer`).
3. Exact group-algebra Fourier diagonalization (`eq:pm`, `eq:decision`): verifying $Z_{\pm}(S) = Z_{\pm}(\varnothing) \sum_{P\in\Pi(S)} \prod_{B\in P} c_{\pm}(B)$ so the vacuum drops out of the MLD decision sign $\operatorname{sgn}(c_-)$, while gauge transformations $\mathbf{c}(B) \mapsto \left(\prod_{i\in B} \lambda_i\right)\mathbf{c}(B)$ preserve the decision logit $X(S)$.
4. Exact swap-gas bijection (`eq:swapgas`) partitioning every deviation $P \triangle P^*$ into disjoint compatible local rearrangements $s = (s^-, s^+)$, plus rotated surface-code detector counts $d(d^2 - 1)$ (giving $24$ detectors at $d = 3$).
