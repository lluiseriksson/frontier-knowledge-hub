# Sweep #7901 — Modal Counting Finite Frames (`arXiv:2611.35606`, Cycle #559)

- **Date:** 2026-12-05
- **Paper:** *Complexity transfer from classical fragments to modal predicate logics of finite Kripke frames*, `arXiv:2611.35606` (`Modal Predicate Logic / Counting Quantifiers / Descriptive Complexity`)
- **Contribution:** [#7633 — `contributions/2026-12-05_modal_counting_finite_frames/NOTE.md`](../contributions/2026-12-05_modal_counting_finite_frames/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7931` | **Lemma ID:** `LEM-2026-12-05-333315919`
- **Verification:** **CLEAN PASS** — verify_modal_counting_finite_frames.py + ModalCountingFiniteFrames.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `3f5a718df88166a1fffc20814f7b5982a6ba90a06b079aad11540a2c34e7668c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Enumerated modal types Typ(F,s) & Typ^{cd}(F,s) across singleton, chain, antichain, and diamond Kripke frames, verifying |Typ(F,s)| <= (2^s+1)^|W|-1 < 2^{(s+1)|W|} and connected collapse to 2^{s|W|}.
Built dual Kripke & symbolic capped-histogram evaluators matching Ex. (hist) (|Typ|=6, kappa=3, 1->2 flip) and proving inflated-model invariance (Lem. eval) and canonical model equivalence (Lem. canonical).
Confirmed parameterwise optimality of kappa = M + v - 1 (Rem. cap) and constructed Prop. classical-counting (3) formulas satisfied at cardinality (M+v-1)*2^s while exhaustively unsatisfiable below that threshold.
