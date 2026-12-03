# Probabilistic, Quantum & Counter Automata Cannot Beat DFA Sequence Prediction: Constructive Lean 4 Affine Optimality, Bloch POVM Bound & Zero-Axiom [] DFA Kernel

- **Original Paper:** Santiago Cifuentes, Santiago Figueira, Ariel Bendersky & Martin Moron, [arXiv:2612.03834](https://arxiv.org/abs/2612.03834)
- **Date (UTC):** 2026-12-03T08:16:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f024c865270c8a19`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_automata_sequence_predictability.py`](src/verify_automata_sequence_predictability.py), [`lean/AutomataSequencePredictability.lean`](lean/AutomataSequencePredictability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Santiago Cifuentes, Santiago Figueira, Ariel Bendersky, and Martin Moron ([arXiv:2612.03834](https://arxiv.org/abs/2612.03834), *Probabilistic, Quantum, and Counter Automata Cannot Beat Deterministic Automata at Predicting Sequences*) prove that probabilistic, finite-dimensional quantum, and fixed-counter predictors have the same asymptotic predictability as deterministic finite-state predictors on every binary sequence.

## Our Verified Contribution

1. **Universal Affine Optimality `L(p) >= min(c0, c1)`, Universal Bloch-POVM Probability Bound `0 <= Tr(rho M_1) <= 1` & Zero-Axiom `[]` 4-State DFA Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that any stochastic or quantum predictor `p = a/D in [0,1]` incurs loss `>= D * min(c0, c1)`, proves via Cauchy-Schwarz that qubit Bloch POVM probabilities always lie in `[0, 1]`, and certifies exact 4-state DFA superiority (`9 <= 12`).
2. **81-Point Bloch-Disk POVM Grid & Multi-State DFA Audit (Python `0/0/0`):** verifies `81x81 = 6561` qubit state/POVM pairs, `12x12x11` stochastic grid, and exact 0-error DFA prediction on periodic sequences.
