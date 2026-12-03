# Scaling Laws for Neural QEC Decoding: Constructive Lean 4 GF(2) CSS Syndrome Linearity, Cut-Crossing Single-Fault Partition & Zero-Axiom Steane [[7,1,3]] Cert

- **Original Paper:** Zhai Wang, Muchun Yang, Boyu Jin & Di Luo, [arXiv:2612.02250](https://arxiv.org/abs/2612.02250)
- **Date (UTC):** 2026-12-03T01:47:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ab2da0776280e7f6`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free `[]`)
- **Files:** [`src/verify_css_decoding_scaling.py`](src/verify_css_decoding_scaling.py), [`lean/CSSDecodingScaling.lean`](lean/CSSDecodingScaling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhai Wang, Muchun Yang, Boyu Jin, and Di Luo ([arXiv:2612.02250](https://arxiv.org/abs/2612.02250), *Scaling Laws for Neural Quantum Error Decoding*) derive low-noise predictive mutual-information scaling laws `~ p log_2(1/p)` across syndrome-logical cuts for finite CSS codes under Pauli noise, controlled by the count of single faults crossing the cut.

## Our Verified Contribution

1. **GF(2) CSS Syndrome Linearity, Stabilizer Invariance, Cut-Crossing Partition Identity & Zero-Axiom Steane `[[7,1,3]]` Cert (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free `[]`):** Proves constructively: (a) universal GF(2) syndrome additivity `syndrome H (e1 ⊕ e2) = syndrome H e1 ⊕ syndrome H e2` and stabilizer invariance `syndrome H (e ⊕ s) = syndrome H e`; (b) exact arbitrary-fault cut-crossing partition identities `|L-only| + |R-only| + |Cross| + |Neither| = |F|` and `|touchesL| + |touchesR| = |L-only| + |R-only| + 2*|Cross|`; and (c) zero-axiom (`[]`) `[[7,1,3]]` Steane CSS orthogonality (`H_X H_Z^T = 0`), logical operator anticommutation, and distinct nonzero single-qubit syndromes.
2. **1,040-Check Steane `[[7,1,3]]` Stabilizer & Cut-Crossing Audit (Python `0/0/0`):** Audits 1,024 stabilizer-shift invariance checks across all 128 error vectors and all 16 syndrome-logical bipartition cuts.
