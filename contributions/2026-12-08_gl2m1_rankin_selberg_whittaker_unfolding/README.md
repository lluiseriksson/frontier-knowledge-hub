# Multivariable Rankin-Selberg Integrals on $\mathrm{GL}(2m+1)$ (arXiv:2612.10482)

- **Source:** arXiv:2612.10482 (*Multivariable Rankin-Selberg Integrals on GL(2m+1)*)
- **Python verifier:** [verify_gl2m1_rankin_selberg_whittaker_unfolding.py](verify_gl2m1_rankin_selberg_whittaker_unfolding.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [Gl2m1RankinSelbergWhittakerUnfolding.lean](lean/Gl2m1RankinSelbergWhittakerUnfolding.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Unfolds two three-variable Rankin-Selberg integrals attached to $(P_{m,m+1}, P_{m,1,m})$ and $(P_{m+1,m}, P_{m,m,1})$ on $\mathrm{GL}_{2m+1}(\mathbb{A})$ to the Whittaker model (`main theorem`).
2. Verifies multiplicative closure of the checkerboard parabolic subgroup $P^0_{2m,1}$ and unipotent subgroup $N_1$ ($n_{i,j}=0$ unless $i \equiv j \pmod 2$), odd-row support of $v_{2m}$, and additive character $\psi_N$ homomorphism.
3. Formalizes parabolic block decompositions on $\mathrm{GL}_{2m+1}$, non-open double-coset unipotent collapse $N_{2m+1-r, r}$ ($r \ge 1$), and checkerboard transitivity.
