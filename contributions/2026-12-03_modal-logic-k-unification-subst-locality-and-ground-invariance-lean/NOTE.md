# Unification for Modal Logic K: Zero-Axiom Lean 4 Kripke Soundness, Substitution-Countermodel Principle, Ground Invariance & Modal-Depth Locality

- **Original Paper:** Paweł Pawłowski, [arXiv:2612.01898](https://arxiv.org/abs/2612.01898)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b45f0824970e301`), Lean 4.36.0 `3/3` (`0 Classical.choice`, `2` axiom-free)
- **Files:** [`src/verify_modal_k_unification.py`](src/verify_modal_k_unification.py), [`lean/ModalKUnificationCore.lean`](lean/ModalKUnificationCore.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paweł Pawłowski ([arXiv:2612.01898](https://arxiv.org/abs/2612.01898), *Unification for Modal Logic `K` is Undecidable*) establishes the undecidability of unification in basic modal logic `K`, relying on Kripke frame validity, substitution countermodels (`lem:countermodel`), modal-depth locality on finite unravellings, and ground-formula substitution invariance.

## Our Verified Contribution

1. **Zero-Axiom Modal `K` Soundness, Substitution-Countermodel Principle, Ground Invariance & Depth Locality (Lean 4):** Proves with **ZERO axioms (`[]`)** Kripke soundness of axiom `K` & necessitation, the exact substitution lemma `sat R V (subst σ φ) w <-> sat R (inducedVal R V σ) φ w`, the unification-countermodel obstruction `FrameValid R (subst σ φ) -> exists V', forall w, sat R V' φ w`, AND ground-formula invariance `isGround φ -> subst σ φ = φ`; PLUS proves exact `d`-step modal-depth locality (`[propext]`, `0 Classical.choice`)!
2. **22,734-Check Finite Kripke Unification & Countermodel Audit (Python `0/0/0`):** Audits `462` K-axiom, `8,316` substitution-lemma, `13,860` depth-locality, and `96` ground-formula checks across Kripke frames, plus explicit irreflexive 1-world countermodel certification refuting `◇⊤ ∧ p_0` under every valuation.
