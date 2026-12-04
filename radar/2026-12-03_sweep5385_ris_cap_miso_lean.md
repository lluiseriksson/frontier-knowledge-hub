# Sweep #5385 — On the Closed-Form (Un-)Solvability of RIS Capacity Optimization in MISO/SIMO: Constructive Lean 4 Universal Coherent-vs-Incoherent RIS Gain proving that constructively aligning two non-negative reflected path amplitudes `a, b` yields coherent received power `(a + b) * (a + b) = a * a + b * b + 2 * (a * b)`, strictly dominating incoherent power `a * a + b * b` whenever `1 <= a ∧ 1 <= b` (`arXiv:2612.05518`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Juan Vidal Alegría, Ove Edfors ([arXiv:2612.05518](https://arxiv.org/abs/2612.05518))
- **Contribution:** `contributions/2026-12-04_ris-cap-miso-lean` (#5221)
- **Verification:** Python `0/0/0` (`27c98d31b78da877`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Coherent-vs-Incoherent RIS Gain proving that constructively aligning two non-negative reflected path amplitudes `a, b` yields coherent received power `(a + b) * (a + b) = a * a + b * b + 2 * (a * b)`, strictly dominating incoherent power `a * a + b * b` whenever `1 <= a ∧ 1 <= b` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RIS MISO/SIMO Coherent Phase-Alignment Array-Gain Dominance Bound) (`0/0/0`):** exact arithmetic audit (`27c98d31b78da877`).
