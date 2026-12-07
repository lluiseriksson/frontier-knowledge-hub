# Cycle 1413 — Iterations of Supercompact Measures & Prikry Sequences

- **arXiv ID**: `2612.07144` (`math.LO`)
- **Author**: Ben-Zion Weltsch
- **Title**: *Iterations of Supercompact Measures and Their Prikry Sequences*

## Key Mathematical Structure
1. **Factor Triangle & Canonical Seeds (`lemma: factor triangle`, `lemma: get a factor map`, `theorem: hamkins`)**: For an elementary embedding `j: M \to N`, derived ultrafilter `D(j, a)` yields `k([f]_D) = j(f)(a)` satisfying `j = k \circ j_D`; canonical `n`-step seeds `\nu^n_i = j_{i+1, n}([\mathrm{id}]_{j_{0, i}(U)})` (`i < n`) exhaust all seeds iff `U` satisfies Hamkins's maximality property.
2. **Critical Sequence & Kunen Inconsistency (`lemma: canon`, `theorem: kunen inconsistency`)**: Iterated ultrapowers generate strictly increasing critical points `\kappa_n = j_{0, n}(\kappa)` with `|j[\lambda]|^{M_1} = \lambda < \kappa_1` and `\kappa_1 \cap j[\lambda] = \kappa`, while `M_n` cannot remain closed under `\lambda = \sup_{n < \omega} j^n(\kappa)` sequences.
3. **Solovay Non-Strong Normality & Derived Transport (`lemma: transport`)**: On `Y = \{y : f(y) \in X \land f(y) \subsetneq y\}`, every `A_x = \{y : f(y) \neq x\}` prevents `Y \cap \Delta^*_x A_x` from intersecting (`Y \cap \Delta^*_x A_x = \emptyset`), breaking strong normality while transporting derived sequences along `P_\delta(\lambda)`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction`, pure stdlib, zero float): [verify_supercompact_prikry_iterations.py](verify_supercompact_prikry_iterations.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [SupercompactPrikryIterations.lean](lean/SupercompactPrikryIterations.lean)
