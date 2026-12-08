# Ideal Solutions in the Prouhet-Tarry-Escott Problem over $\mathbb{Z}[\omega]$ (`arXiv:2612.08505`)

**Paper:** *Ideal solutions in the Prouhet--Tarry--Escott problem over the Eisenstein integers* (Michael J. Mossinghoff, arXiv:2612.08505).

## Verified Mathematical Content

1. **Letac Size-9 Solutions & Appendix Menagerie over $\mathbb{Z}[\omega]$:** Exact $\mathbb{Z}[\omega]$ ($\omega^2 = -1 - \omega$) verification of both classical size-9 integer solutions (`eqnPTEKnown9`), $\mathbb{F}_{29}$ local obstructions (`eqnLocal29`), and 9 explicit 3-fold symmetric size-9 solutions over $\mathbb{Z}[\omega]$ across all moments $1 \le k \le 8$.
2. **Infinite Rank-2 Family of Size 12 (`thmE12`):** Exact verification of eigenform $\Phi(U,V) = \Phi(U',V')$, discriminant $\Delta(F) = 680625 = 3^2 \cdot 5^4 \cdot 11^2$, Cremona `330e2` Weierstrass substitutions, and 7 explicit 6-fold symmetric size-12 tuples solving all moments $1 \le k \le 11$.

## Verification Artifacts

- `verify_eisenstein_pte_ideal_solutions.py` — Pure-stdlib exact $\mathbb{Z}[\omega]$ verifier (`python -W error`).
- `lean/EisensteinPteIdealSolutions.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).
