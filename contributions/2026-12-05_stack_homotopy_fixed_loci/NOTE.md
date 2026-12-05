# Fixed Loci vs Homotopy Fixed Loci of Differentiable Stacks (arXiv:2611.36227)

- **Source:** Leone Parasporo, *On the Fixed Loci of a Differentiable Stack*, [arXiv:2611.36227](https://arxiv.org/abs/2611.36227).
- **Domain:** Differential Geometry / Lie Groupoids & Differentiable Stacks

## Core Technical Mechanism
1. **Stabilizer-Theoretic (`M^G`) vs Homotopy (`M^{hG}`) Fixed Loci (`thm:comparison`):** For a compact Lie group `G` acting on a separated differentiable stack `M`, the comparison morphism `M^{hG} -> M^G` is a representable submersion whose local chart fibers over `[F/K]` decompose as `coprod_{[\sigma] in S_pi/K} [F/K_\sigma]`, with `K_\sigma = C_K(\sigma)`. Properness holds iff `S_{\pi_x}/H_x` is finite everywhere.
2. **Weighted Projective Line Asymmetry (`ex:weighted-proj-line`):** For `P(a,b) = [S^3 / S^1]` with `S^1`-action `g.(z_1, z_2) = (g z_1, z_2)`, `P(a,b)^G ~ B mu_a \sqcup B mu_b`, whereas fixed sectors `M^{\varphi_n}` require `a n + 1 = 0` or `b n = 0`. Thus `P(a,b)^{hG}` has TWO components (`B mu_a \sqcup B mu_b`) when `a = 1`, and drops to ONE component (`B mu_b`) whenever `a > 1`!
3. **Non-Regular `[C^2 / S^1]` Sector Decomposition (`ex:proper-nonregular-homotopy-fixed`):** For diagonal `K=S^1` and `G=S^1` acting as `(g z_1, g^{-1} z_2)`, `M^{\varphi_{-1}} = C x {0}`, `M^{\varphi_1} = {0} x C`, and every `n != +-1` contributes an isolated `B S^1` sector at the origin (`M^{\varphi_n} = {0}`), matching `S_{\pi_0} ~ Z`.
4. **Weak Action & H^2 Obstruction (`ex:trivial-fixed-action`):** For `G = K = Z/2`, the trivial action gives `(BK)^{hG} ~ BK \sqcup BK` (`2` splittings), while the non-split central extension `0 -> Z/2 -> Z/4 -> Z/2 -> 0` has associator cocycle `c(1,1) = (s(1)+s(1)-s(0))/2 = 1 in H^2(Z/2, Z/2)`, leaving `(BK)^G ~ BK` yet `(BK)^{hG} ~ \emptyset`.

## Files
- `verify_stack_homotopy_fixed_loci.py`: zero-float exact verification of `P(a,b)` character-sector solvability, `[C^2/S^1]` splitting sector counts, `(BZ/2)` group cohomology 2-cocycle non-coboundary check, and `S^1 -> Z` discrete fiber properness witness.
- `StackHomotopyFixedLoci.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
