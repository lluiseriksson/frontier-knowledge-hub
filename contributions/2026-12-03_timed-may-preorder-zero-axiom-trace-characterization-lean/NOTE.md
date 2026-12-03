# The MAY-Preorder for Timed Asynchronous Systems: 100% Zero-Axiom Lean 4 Preorder Laws, Weak Timed Trace Equivalence & Maximal-Progress Separation Witness

- **Original Paper:** Giovanni Bernardi, Maryline Zhang & Pedro Ribeiro, [arXiv:2612.01330](https://arxiv.org/abs/2612.01330)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`39b766389ba15983`), Lean 4.36.0 `3/3` (**ALL 3 AXIOM-FREE `[]`!**)
- **Files:** [`src/verify_timed_may_preorder.py`](src/verify_timed_may_preorder.py), [`lean/TimedMayPreorder.lean`](lean/TimedMayPreorder.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giovanni Bernardi, Maryline Zhang, and Pedro Ribeiro ([arXiv:2612.01330](https://arxiv.org/abs/2612.01330), *The MAY-preorder for Timed Systems with Asynchronous Communication*) axiomatize the timed MAY-preorder, prove it coincides with weak timed trace inclusion, and prove this equivalence breaks under maximal progress.

## Our Verified Contribution

1. **100% Zero-Axiom (`[]`) Axiomatic Timed MAY-Preorder Metatheory (Lean 4 `3/3`, ALL 3 AXIOM-FREE `[]`!):** Over any abstract timed testing interface `TimedTesting Proc Test Trace`: (a) proves reflexivity, transitivity, and trace-inclusion soundness (`TraceLe → MayLe`) with **ZERO AXIOMS `[]`**; (b) proves the exact characteristic-test equivalence `MayLe S p q ↔ TraceLe S p q` with **ZERO AXIOMS `[]`**; and (c) constructs a **ZERO-AXIOM `[]`** maximal-progress separation witness where standard `TraceLe` and `MayLe` hold yet urgent-`τ` maximal-progress pruning breaks `MayLe`!
2. **512-Check Finite Timed-Trace & Maximal-Progress Audit (Python `0/0/0`):** Exhaustively audits all 256 process pairs for `MayLe ↔ TraceLe`, all 256 transitivity chains, and the maximal-progress separation witness.
