# Cycle 1420 — Automaticity & Gap Criteria for Algebraic Continued Fractions

- **arXiv ID**: `2612.06447` (`math.NT`, `math.CO`)
- **Authors**: Yining Hu, Nikita Kalinin
- **Title**: *Automaticity and gap criteria for algebraic continued fractions in finite characteristics*

## Key Mathematical Structure
1. **`p`-Automaticity of Algebraic Partial Quotients (`thm:auto`)**: Over `\mathbb{F}_p(\mathcal{A})`, if `\alpha = [0; t_1, t_2, \dots] \in \mathbb{F}_p[[\mathcal{A}^{-1}]]` is algebraic, the word `\mathbf{t}` is `p`-automatic.
2. **Mean-Gap Criterion (`thm:mean-gap`)**: Successive positions `n_0 < n_1 < \dots` of an infinitely recurring partial quotient satisfy bounded gap averages `\sup_{M \ge 1} \frac{1}{M} \sum_{k=0}^{M-1} e_k < \infty` where `e_k = n_{k+1} - n_k - 1`.
3. **Arithmetic Gap Criterion & Power-of-`p` Transcendence (`thm:arithmetic-gap`, `coro:power-of-p`)**: The prime-to-`p` set `\{\varphi_p(e_k + 1) : k \ge 0\}` is finite (`\varphi_p(n) = n / p^{v_p(n)}`); placing `a` at `n_k = p^k` yields `e_k = (p - 1)p^k - 1` with `\sum_{k=0}^{M-1} e_k = p^M - 1 - M`, diverging on average (`(p^M - 1 - M)/M \to \infty`) and witnessing transcendence.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction` mean gaps & `v_p`/`\varphi_p`, zero float): [verify_charp_continued_fractions_gaps.py](verify_charp_continued_fractions_gaps.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [CharpContinuedFractionsGaps.lean](lean/CharpContinuedFractionsGaps.lean)
