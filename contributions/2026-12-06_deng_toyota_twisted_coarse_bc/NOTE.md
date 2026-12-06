# Twisted Coarse Baum-Connes Conjecture with Stable Coarse Algebras and Relative Hyperbolic Groups

- **arXiv:** [2509.06876](https://arxiv.org/abs/2509.06876)
- **Authors:** Jintao Deng, Ryo Toyota
- **Domain:** Coarse Geometry, Operator Algebras & Higher Index Theory
- **Theorem Target (`#1054`):** Theorem 1 (Coarse Equivalence Invariance), Subspace Inheritance, Theorem `main` (Relative Hyperbolic Equivalence), and Corollary (*The twisted coarse Baum--Connes conjecture and relative hyperbolic groups*)

## Core Results Captured

1. **Stable Coarse Algebras & Permanence Principles (Theorem 1 & Subspace Theorem):**
   Introduces *stable* coarse algebras `\Gamma(X, A \otimes K) \subset \ell^\infty(X, A \otimes K)` (closed under `B(H)`-multiplication, matrix stabilization, and partial-translation pullbacks), proves twisted Roe algebras `C^*(M; \Gamma(X, A \otimes K))` are invariant under coarse equivalences `M -> N`, and establishes subspace and union permanence for the twisted coarse Baum-Connes conjecture (`BCC_st`) — solving the failure of naive subspace inheritance in the untwisted coarse Baum-Connes conjecture.
2. **Characterization for Relatively Hyperbolic Groups Without Finite `\underline{E}H_i` (Theorem `main`):**
   Removes Fukaya-Oguni's restrictive finite-cocompact-\underline{E}H_i hypothesis via decomposition complexity: a finitely generated group `G` hyperbolic relative to `{H_1, ..., H_N}` satisfies the twisted coarse Baum-Connes conjecture for all stable coarse algebras **if and only if** each peripheral subgroup `H_i` does.
3. **Coarse Baum-Connes for Non-Coarsely-Embeddable Extensions:**
   Deduces the classical coarse Baum-Connes conjecture whenever `G` is hyperbolic relative to peripherals `{H_i}` that are extensions of groups coarsely embeddable into Hilbert space (covering Arzhantseva-Tessera non-coarsely-embeddable examples).

## Verification Artifacts

- `verify_deng_toyota_twisted_coarse_bc.py`: Zero-float stdlib Python check verifying (1) partial-translation composition boundedness `d(x, w(v(x))) <= d(x, v(x)) + d(v(x), w(v(x)))` and Lipschitz coarse-equivalence stability of finite-propagation bands on discrete Cayley nets, (2) finite asymptotic decomposition complexity (`FDC` / uniform coarse partition bounds) preserving stable matrix projections `M_n(\Gamma)` and localization algebra evaluation maps, and (3) Mayer-Vietoris exactness across peripheral coset unions `H_i`.
- `DengToyotaTwistedCoarseBc.lean`: Lean 4.36.0 formalization of 20 coarse partial-translation propagation triangle inequalities, Rips complex radius bounds, and stable matrix rank identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
