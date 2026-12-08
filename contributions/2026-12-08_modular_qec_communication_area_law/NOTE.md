# Notes on arXiv:2612.08578 — Classical Communication Area Laws & Selective Risk Trade-offs in Modular QEC

- **arXiv ID:** `2612.08578`
- **Title:** *Classical Communication Area Laws and Rate--Exponent Trade-offs in Modular Quantum Error Correction*
- **Author:** Vicenzo Scavino Alfaro
- **Domain:** Quantum Error Correction / Information Complexity / Modular Decoding (`quant-ph`)

## Core Mathematical Structure Verified

1. **Spatial & Space-Time Communication Area Laws (`thm:1`, `thm:3`, `thm:7`, `thm:9`):**
   On an odd $n \times n$ unrotated CSS surface-code patch shared across a seam of length $n$, the Frontier strip protocol achieves a positive error exponent using $1$ frame bit plus $(L - 1)$ seam contact bits per round ($L$ bits total for $1$ round; $(L-1)T + 1$ bits for $T$ phenomenological rounds; $(L-1)(T+1) + 1$ bits with destructive final readout at $r_b \le 10^{-3}$, $r_l \le 10^{-2}$). Conversely, sublinear budgets $b = o(n)$ suffer zero asymptotic exponent even with adaptive feedback. Vanishing risk (`thm:3`) holds whenever $b(n) \to \infty$ once $3\theta < 1$ ($\theta = 2\sqrt{p(1-p)}$) and strip error bound $q_0 = p + \frac{12\theta^2}{(1-3\theta)^2} < \frac{1}{2}$ (valid at $p = 1/300$).

2. **Walsh Odd Boundary Mode Rank Lower Bound (`thm:4`, `eq:modes`):**
   For independent bit/phase Pauli noise, summing the top $2^b$ squared singular values $\lambda_J^2 = (1-2p)^{2|J|}\mathbb{E}[a_J^2]\mathbb{E}[d_J^2]$ gives the exact spectral rank bottleneck $S_b$ bounding the selective risk at coverage $\alpha \in (0, 1]$:
   $$R^*_d \ge \frac{[1 - \sqrt{S_b}/\alpha]_+}{2}.$$

3. **Flagged Erasure Strip Compression & Comb Direction Asymmetry (`thm:5`, `thm:6`):**
   - **Flagged erasures:** Encoding noncrossing nested boundary contacts on width-$L$ strip uses at most $3L + 2$ bits (strictly compressing $\Theta(n^2)$ bulk views) and yields exact selective risk $R_{\rm strip}(\alpha) = \frac{[q_{L,n}(t) + \alpha - 1]_+}{2\alpha}$, identically zero whenever $q_{L,n}(t) \le 1 - \alpha$.
   - **Asymmetric repetition comb:** Rung flipped odds satisfy $q = 2p(1-p) > p$ for all $p \in (0, 1/2)$ (exact gap $q - p = p(1-2p) > 0$), making the reverse two-round communication rate $H_2(p)$ strictly smaller than the forward one-way rate $H_2(q)$ to reach the joint selective exponent $2D = 2(1-2p)\ln\frac{1-p}{p}$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_modular_qec_communication.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/ModularQecCommunicationAreaLaw.lean` (`20` constructive `Init`-only theorems in `namespace ModularQecCommunicationAreaLaw`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
