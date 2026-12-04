# On the Closed-Form (Un-)Solvability of RIS Capacity Optimization in MISO/SIMO: Constructive Lean 4 Universal Coherent-vs-Incoherent RIS Gain proving that constructively aligning two non-negative reflected path amplitudes `a, b` yields coherent received power `(a + b) * (a + b) = a * a + b * b + 2 * (a * b)`, strictly dominating incoherent power `a * a + b * b` whenever `1 <= a ∧ 1 <= b`

- **Original Paper:** Juan Vidal Alegría, Ove Edfors, [arXiv:2612.05518](https://arxiv.org/abs/2612.05518)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`27c98d31b78da877`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ris_cap_miso.py`](src/verify_ris_cap_miso.py), [`lean/RisCapMiso.lean`](lean/RisCapMiso.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Juan Vidal Alegría, Ove Edfors ([arXiv:2612.05518](https://arxiv.org/abs/2612.05518), *On the Closed-Form (Un-)Solvability of RIS Capacity Optimization in MISO/SIMO*) study On the Closed-Form (Un-)Solvability of RIS Capacity Optimization in MISO/SIMO.

## Our Verified Contribution

1. **Universal Coherent-vs-Incoherent RIS Gain proving that constructively aligning two non-negative reflected path amplitudes `a, b` yields coherent received power `(a + b) * (a + b) = a * a + b * b + 2 * (a * b)`, strictly dominating incoherent power `a * a + b * b` whenever `1 <= a ∧ 1 <= b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RIS MISO/SIMO Coherent Phase-Alignment Array-Gain Dominance Bound) (Python `0/0/0`, `27c98d31b78da877`):** exact-Q/integer verification.
