# Quantum theory of electron energy-loss spectroscopy: Constructive Lean 4 Universal EELS Energy Conservation proving incident fast-electron energy `eIn` split into scattered outgoing electron `eOut` and transferred sample excitation quantum `1 <= dE` (`eOut + dE = eIn`) satisfies `eOut < eIn` and `eIn - eOut = dE`.

- **Original Paper:** Michael J. Landry, Abhijatmedhi Chotrattanapituk, Ashley S. Dale et al., [arXiv:2611.36551](https://arxiv.org/abs/2611.36551)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7bd4d258405615a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eels_qtheory.py`](src/verify_eels_qtheory.py), [`lean/EelsQtheory.lean`](lean/EelsQtheory.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michael J. Landry, Abhijatmedhi Chotrattanapituk, Ashley S. Dale et al. ([arXiv:2611.36551](https://arxiv.org/abs/2611.36551), *Quantum theory of electron energy-loss spectroscopy*) study Quantum theory of electron energy-loss spectroscopy.

## Our Verified Contribution

1. **Universal EELS Energy Conservation proving incident fast-electron energy `eIn` split into scattered outgoing electron `eOut` and transferred sample excitation quantum `1 <= dE` (`eOut + dE = eIn`) satisfies `eOut < eIn` and `eIn - eOut = dE`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Electron Energy-Loss Spectroscopy Beam-to-Sample Energy Conservation) (Python `0/0/0`, `d7bd4d258405615a`):** exact-Q/integer verification.
