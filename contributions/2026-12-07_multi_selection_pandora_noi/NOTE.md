# Cycle #1373 — Multi-Selection Pandora's Problem with Nonobligatory Inspection

- **Source:** [arXiv:2612.07825](https://arxiv.org/abs/2612.07825) (`cs.GT` / `cs.DS`)
- **Authors:** Hedyeh Beyhaghi, Tianyang Han, Ahmed Luqman
- **Scope:** Exact `fractions.Fraction` verification of Lemma `lem:greedy-match` excess matching, Lemma `lem:g-monotone` boundary Lipschitz sensitivity, and exact $2$-selection stochastic DP solver over finite distributions demonstrating adaptive closed-claim branching (`prop:gap`, `prop:structure:prefix`), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_multi_selection_pandora_noi.py`](verify_multi_selection_pandora_noi.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`MultiSelectionPandoraNoi.lean`](lean/MultiSelectionPandoraNoi.lean)
