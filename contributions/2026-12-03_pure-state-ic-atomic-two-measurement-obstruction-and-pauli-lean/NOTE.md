# Informational Completeness for Pure Quantum States: Constructive Lean 4 Atomic 2-Measurement Conjugation Obstruction, Z[i] Phase Invariance & 4-Measurement Pauli Identity

- **Original Paper:** Lukas Liehr, Daniel Omer, Ben Pineau & Mitchell A. Taylor, [arXiv:2612.01251](https://arxiv.org/abs/2612.01251)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f5d93a5ffda5406`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_pure_state_ic.py`](src/verify_pure_state_ic.py), [`lean/PureStateIC.lean`](lean/PureStateIC.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lukas Liehr, Daniel Omer, Ben Pineau, and Mitchell A. Taylor ([arXiv:2612.01251](https://arxiv.org/abs/2612.01251), *Informational completeness for pure quantum states: minimality and stability*) resolve Wright's conjecture on non-atomic spaces via 2 measurements (`|ψ|^2`, `|U ψ|^2`), prove 5 measurements suffice for uniform stability, and note that 2-measurement informational completeness fails in the presence of atoms.

## Our Verified Contribution

1. **Atomic 2-Measurement Conjugation Obstruction, `ℤ[i]` Global-Phase Invariance & 4-Measurement Pauli Identity (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively over exact Gaussian integers `Gauss = ℤ[i]`: (a) for EVERY real `2×2` measurement matrix `[[a,b],[c,d]]` and EVERY pure qubit state `(x, y) ∈ ℤ[i]^2`, complex conjugation `(x, y) ↦ (x̄, ȳ)` preserves ALL 4 Born intensities `|x|^2, |y|^2, |ax+by|^2, |cx+dy|^2`; (b) `(1, i)` and `(1, -i)` are strictly phase-inequivalent (`¬∃ u ∈ ℤ[i], u·(1,i) = (1,-i)`), certifying the atomic 2-measurement obstruction; (c) global unit-phase invariance (`|u|^2 = 1`) of both intensities and off-diagonal coherence `x̄ y`; and (d) the 4-measurement Pauli Bloch-sphere purity identity `X^2 + Y^2 + Z^2 = N^2`.
2. **276-Check Gaussian-Integer Phase-Retrieval & Tomography Audit (Python `0/0/0`):** Audits 144 atomic 2-measurement conjugation obstructions (28 phase-inequivalent witnesses), 96 unit-phase invariance checks, and 36 Pauli reconstruction checks.
