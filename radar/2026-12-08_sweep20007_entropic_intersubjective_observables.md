# Sweep #20007 — Entropic Derivations of Composition Rule, Spectrality, and Quantum Theory from Intersubjective Observables (`arXiv:2612.11629`, Cycle #2000)

- **Date:** 2026-12-08
- **Paper:** *Entropic Derivations of Composition Rule, Spectrality, and Quantum Theory from Intersubjective Observables*, `arXiv:2612.11629` (`Quantum Foundations & General Probabilistic Theories (quant-ph)`)
- **Contribution:** [#18511 — `contributions/2026-12-08_entropic_intersubjective_observables/NOTE.md`](../contributions/2026-12-08_entropic_intersubjective_observables/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20037` | **Verifier SHA-256:** `99ec5303cda7ceeb7a7c556075f7b2b8c69ef2db6858c16a36d016773fd9ed7e`
- **Verification:** **CLEAN PASS** — `python -W error verify_entropic_intersubjective_observables.py` -> `CHECKS=12`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EntropicIntersubjectiveObservables.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 12 exact-Q Padé relative-entropy consistency identities, GPT effect involutions, and bipartite log2(N_A N_B) composition additivities
- Formalized 20 Init-only Lean 4.36.0 theorems including consistencyRelEnt_nonneg, effectComplement_involution, and entropy_reconstruct_sum (ALL_ZERO_BAD)
