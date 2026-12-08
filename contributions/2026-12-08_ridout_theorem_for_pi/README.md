# Ridout's Theorem for $\pi$ (`arXiv:2612.11441`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of $p$-adic prime-part lower bounds for rational approximations to $\pi$ (arXiv:2612.11441):

- Exact $\mathbb{Q}$ verification over continued-fraction convergents $p_j/q_j$ of $\pi = [3; 7, 15, 1, 292, 1, 1, 1, 2, 1]$ and $P,D$-free parts $s_P(|p|), s_D(q)$ satisfying $|\pi - p/q| > s_P(|p|) s_D(q) q^{-(2+\varepsilon)}$.
- Verification of the 15-block template distinct-value obstruction ($|\text{blocks}| \ge 3$) across base-10/base-2 expansions of $\pi$.

## Files
- `verify_ridout_theorem_for_pi.py` — pure-stdlib zero-float continued-fraction & $S$-unit verifier.
- `lean/RidoutTheoremForPi.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
