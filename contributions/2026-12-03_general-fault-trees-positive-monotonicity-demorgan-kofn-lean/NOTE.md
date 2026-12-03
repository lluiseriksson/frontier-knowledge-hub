# General Fault Trees in Lean 4: Zero-Dependency Metatheory for Positive Monotonicity, De Morgan Dualization of k-of-n Gates & Exact Boundary Collapses

- **Original Paper:** Adnan Rashid, [arXiv:2612.02057](https://arxiv.org/abs/2612.02057)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a4d660f788f97b9f`), Lean 4.36.0 `3/3` (`0 Classical.choice`, `2` axiom-free)
- **Files:** [`src/verify_general_fault_trees.py`](src/verify_general_fault_trees.py), [`lean/GeneralFaultTreeMetatheory.lean`](lean/GeneralFaultTreeMetatheory.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adnan Rashid ([arXiv:2612.02057](https://arxiv.org/abs/2612.02057), *Formal Semantics and Machine-Checked Metatheory for General Fault Trees in Lean 4*) develops formal Boolean semantics and metatheory for general fault trees with basic events, constants, AND/OR/NOT/XOR, and `k`-of-`n` voting gates, including monotonicity for positive trees and De Morgan dualization.

## Our Verified Contribution

1. **Zero-Dependency, Zero-`Classical.choice` General Fault Tree Metatheory (Lean 4):** Over the full inductive `GFTree` AST (`be`, `const`, `and`, `or`, `not`, `xor`, `kofn`), proves with **ZERO axioms (`[]`)** both monotonicity of ALL nested positive fault trees (including arbitrary `k`-of-`n` gates!) AND all 4 exact `k`-of-`n` boundary collapses (`k=0 -> true`, `k=1 -> OR`, `k=n -> AND`, `k>n -> false`), PLUS constructive De Morgan dualization (`eval (!v) (dual t) = !(eval v t)` with `k -> n + 1 - k` for well-formed `k`-of-`n` gates, `0 Classical.choice`)!
2. **Exhaustive Monotonicity, Minimal Cut Set DNF & Dualization Audit (Python `0/0/0`):** Runs `1,536` monotonicity checks, `512` minimal-cut-set DNF equivalence checks, and `768` De Morgan dual checks including `k`-of-`n` duals.
