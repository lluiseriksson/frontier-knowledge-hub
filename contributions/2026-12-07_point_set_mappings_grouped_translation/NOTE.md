# Cycle #1392 — Point Set Mappings under Grouped Translation

- **Source:** [arXiv:2612.07440](https://arxiv.org/abs/2612.07440) (`cs.CG`)
- **Authors:** Thomas C. van Dijk, Erwin Glazenburg, Lotte Lakeman, Wouter Meulemans, Anna Schenfisch, Arjen Simons, Kevin Verbeek
- **Scope:** Exact rational (`fractions.Fraction`) and integer verification of grouped point-set translation transformations (`sec:prelim`): additive difference-vector superposition $\sum_{G \in \mathcal{F}_i} \tau(G) = b_i - a_i$, small-parsimony dynamic programming on laminar hierarchies (`thm:matchedgiventreecount`), 1D free-translation minimum length $\mathrm{MLFT}_1$ via sorted displacement telescoping, and explicit counterexamples separating triangle-inequality-preserving (Free / Given-Matched) from non-metric variants (Disjoint / Hierarchical in $\ge 2$D / Unmatched Given) per Tables `tab:overview_matched` and `tab:overview_unmatched`, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_point_set_mappings_grouped_translation.py`](verify_point_set_mappings_grouped_translation.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`PointSetMappingsGroupedTranslation.lean`](lean/PointSetMappingsGroupedTranslation.lean)
