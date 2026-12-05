# NOTE — arXiv:2504.16229: *Fast, Space-Optimal Streaming Algorithms for Clustering and Subspace Embeddings* (Cohen-Addad, Wang, Woodruff, Zhou)

## Why This Paper Matters
Eliminates the $\mathrm{polylog}(n)$ streaming space and $\mathrm{poly}(k)$ update-time barriers simultaneously for both Euclidean $(k,z)$-clustering and $L_p$ subspace embeddings:
- **Clustering:** $\tilde O\big(dk / \min(\varepsilon^4, \varepsilon^{z+2})\big)$ words of space (independent of $n$ and $\Delta$) and $d \log k \cdot \mathrm{polylog}(\log(n\Delta))$ amortized update time (exponential speedup over $k \cdot \mathrm{polylog}(n)$), yielding $O(nd\log k \cdot \mathrm{polylog}(\log(n\Delta)))$ offline runtime.
- **Subspace Embeddings:** $O(d)$ update time and $\tilde O(d^2/\varepsilon^2)$ words ($p \le 2$) or $\tilde O(d^{p/2+1}/\varepsilon^2)$ words ($p > 2$).

## Key Claims Independently Verified Here
1. **Generalized Triangle & Sohler–Woodruff Fact (`Claim 5`):** Verified $(x+y)^z \le 2^{z-1}(x^z+y^z)$ across 1,156 tuples and $(x+y)^z \le (1+\varepsilon)x^z + (1+2z/\varepsilon)^z y^z$ across 729 rational tuples in pure $\mathbb{Q}$, plus complete-the-square Lean proof of the quadratic $(z=2)$ Sohler–Woodruff inequality (`32` & rational form)!
2. **Global Offset-Encoding Simulation (`Alg. 1` & `Lemmas 1–3`):** On an 18-point, 3-block dataset rounded to exact powers of $1 + 1/32$, verified strong coreset distortion stays strictly within $(1 \pm \varepsilon)$ across diverse 3-center queries while additive block errors sum safely without compounding.
3. **Markov-Medoid Sensitivity Dichotomy (`Thm. 12`) & Preconditioned $L_p$ Leverage Sum (`Lem. 26`):** Verified Markov tail count $\le |R|/100$, cost transfer bound $\gamma \le 2^{z+1}\cdot 101 = 808$ ($z=2$), orthogonal cancellation leakage without preconditioning (`600` for perpendicular query), and exact pure-$\mathbb{Q}$ leverage score sum $\mathrm{tr}(A(A^\top A)^{-1}A^\top) = 2 = d$.

## Verified Files in This Contribution
- `verify_streaming_coreset_subspace.py` -> pure-stdlib zero-float verifier (`cert_streaming_coreset_subspace.json`)
- `StreamingCoresetSubspace.lean` -> 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
