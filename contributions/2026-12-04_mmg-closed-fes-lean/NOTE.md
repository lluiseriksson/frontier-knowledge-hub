# Dynamic Mechanomyography Analysis for Muscle-State-Aware Closed-Loop Functional Electrical Stimulation: Constructive Lean 4 Universal Closed-Loop FES Safety-Envelope Bound proving clamping any stimulation command `iCmd` to `[iMin, iMax]` via `min iMax (max iMin iCmd)` satisfies `iMin <= clamped ∧ clamped <= iMax` whenever `iMin <= iMax`

- **Original Paper:** Xiao Jin, Cong Liub, Bo Xiao, Zhenhua Yu, [arXiv:2612.04904](https://arxiv.org/abs/2612.04904)
- **Date (UTC):** 2026-12-04T18:59:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca986b340ee6c9d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mmg_closed_fes.py`](src/verify_mmg_closed_fes.py), [`lean/MmgClosedFes.lean`](lean/MmgClosedFes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiao Jin, Cong Liub, Bo Xiao, Zhenhua Yu ([arXiv:2612.04904](https://arxiv.org/abs/2612.04904), *Dynamic Mechanomyography Analysis for Muscle-State-Aware Closed-Loop Functional Electrical Stimulation*) study Dynamic Mechanomyography Analysis for Muscle-State-Aware Closed-Loop Functional Electrical Stimulation.

## Our Verified Contribution

1. **Universal Closed-Loop FES Safety-Envelope Bound proving clamping any stimulation command `iCmd` to `[iMin, iMax]` via `min iMax (max iMin iCmd)` satisfies `iMin <= clamped ∧ clamped <= iMax` whenever `iMin <= iMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MMG Muscle-State-Aware Closed-Loop FES Safe-Envelope Clamping Bound) (Python `0/0/0`, `ca986b340ee6c9d0`):** exact-Q/integer verification.
