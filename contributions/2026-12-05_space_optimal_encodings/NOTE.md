# Cycle #466 — arXiv:2611.40650 (`Space-Optimal Streaming Algorithms via Efficient Encodings`)

**Authors:** Liudeng Wang, David P. Woodruff, Shenghao Xie, Samson Zhou (Texas A&M / CMU)
**Source:** [arXiv:2611.40650](https://arxiv.org/abs/2611.40650) (`main.tex`)

## Key Findings & Independent Verification

1. **$(k,z)$-Clustering $n$-Independent Word Bound & Quantized Offset Coreset (`thm:main`, `alg:coreset:cluster`):**
   - Breaks the $\mathrm{polylog}(\log n)$ barrier of [CWZ23] down to $\tilde{\mathcal{O}}(dk / \min(\varepsilon^4, \varepsilon^{z+2}))$ words of space independent of stream size $n$ and aspect ratio $\Delta$, matching offline coreset lower/upper bounds by pairing a single global constant-factor center sketch $C'$ with $\mathcal{O}(\log k + d \log(1/\varepsilon'))$-bit exponent-encoded quantized offsets $x' = \pi_{C'}(x) + y$.
   - Verified Sohler–Woodruff Claim 5 across $96$ exact `(z, eps, x, y)` cases and simulated quantized offset coresets ($12$ points in $\{1..64\}^3$, $\varepsilon' = 1/64$, $6$ query center sets), confirming all relative objective distortions lie strictly inside $\varepsilon = 1/4$ and satisfy Lemma `lem:x:to:xprime:cluster`.
2. **$L_p$ Subspace Embeddings via Well-Conditioned Preconditioning (`thm:lp:inf`, `alg:coreset:embedding`):**
   - Achieves $\tilde{\mathcal{O}}(d^2/\varepsilon^2)$ words ($p \in [1, 2]$) and $\tilde{\mathcal{O}}(d^{p/2+1}/\varepsilon^2)$ words ($p > 2$), matching the Li–Woodruff–Wang lower bound without $\mathrm{polylog}(n)$ overhead.
   - Demonstrated why naive entrywise quantization fails on ill-conditioned cancellation pairs ($\|\mathbf{A}\mathbf{v}\|_1 = 3$ vs distorted naive L1 along adversarial $\mathbf{v} = (1, -1)$), whereas rounding $\mathbf{B} = \mathbf{A}\mathbf{P}$ via exact deterministic preconditioner $\mathbf{P}$ and reconstructing $\mathbf{A}' = \mathbf{B}'\mathbf{P}^{-1}$ keeps relative `L_1` and `L_2^2` distortions tightly bounded across all test vectors.
3. **Rank-$k$ Projection-Cost Preservation (`thm:pcp`):**
   - Stores head $\mathbf{A}_k$ (top-$k$ right singular span projection) in high precision and exponent-quantizes residual $\mathbf{D} = \mathbf{A} - \mathbf{A}_k$, verified via exact `Fraction` Frobenius residual optimality $\|\mathbf{D}\|_F^2 \le \|\mathbf{A} - \mathbf{A}\mathbf{P}\|_F^2$ across rank-$1$ test projections.

## Paper LaTeX Errata Noted During Audit
- **Line 877** (proof of `lem:x:to:xprime:cluster`): states $\mathrm{Cost}(C, X') \le \gamma \cdot \mathrm{Cost}(C, X)$ where the intended constant-factor guarantee is $\mathrm{Cost}(C', X) \le \gamma \cdot \mathrm{Cost}(C, X)$.
- **Line 1202** (`lem:x:to:xprime:embedding`) & **Line 1250**: missing $p$-th power on the middle norm $\|\mathbf{A}'\mathbf{x}\|_p$ and $\|\mathbf{A}\mathbf{x}\|_1$ typo instead of $\|\mathbf{A}\mathbf{x}\|_p^p$.
