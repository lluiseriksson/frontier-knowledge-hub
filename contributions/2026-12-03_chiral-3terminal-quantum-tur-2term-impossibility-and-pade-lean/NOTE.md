# Thermodynamic Uncertainty Relations for a Chiral Three-Terminal Quantum Machine: Constructive Lean 4 Universal 2-Terminal Work+Cooling Impossibility, Zero-Axiom [] 3-Terminal Coexistence & TUR Pade Floor

- **Original Paper:** Gaetano Sammartino, Antonio D'Abbruzzo, Vittorio Giovannetti & Vasco Cavina, [arXiv:2612.04346](https://arxiv.org/abs/2612.04346)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`172539d0781ecb17`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_chiral_3terminal_quantum_tur.py`](src/verify_chiral_3terminal_quantum_tur.py), [`lean/Chiral3TerminalQuantumTUR.lean`](lean/Chiral3TerminalQuantumTUR.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gaetano Sammartino, Antonio D'Abbruzzo, Vittorio Giovannetti, and Vasco Cavina ([arXiv:2612.04346](https://arxiv.org/abs/2612.04346), *Thermodynamic uncertainty relations for a chiral three-terminal quantum machine*) derive TURs for three-terminal chiral quantum machines, the minimal terminal count permitting simultaneous work extraction and refrigeration.

## Our Verified Contribution

1. **Universal 2-Terminal Impossibility, Zero-Axiom `[]` 3-Terminal Coexistence Witness & Strict Barato-Seifert TUR Pade Floor (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal 2-terminal impossibility: for ANY `0 < beta_h < beta_c`, First Law `W = J_h + J_c` and Second Law `-beta_h J_h - beta_c J_c >= 0` make `W > 0` AND `J_c > 0` IMPOSSIBLE (`False`); (b) **ZERO-AXIOM `[]`** exact 3-terminal coexistence witness (`W = 2 > 0`, `J_c = 1 > 0`, `Sigma = 3 > 0`); and (c) universal strict TUR Pade surplus `2*(a - b)^2 > 0` for all `a > b` (`Q_TUR >= 2 + (2/3)*u^2 > 2`).
2. **16-Config 2-Terminal Obstruction, 4-Config 3-Terminal Coexistence & 7-Ratio Rational TUR Audit (Python `0/0/0`):** Certifies 2-terminal impossibility, 3-terminal simultaneous work+cooling, and exact rational odd-series TUR lower bounds.
