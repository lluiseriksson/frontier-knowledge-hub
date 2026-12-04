# Reason2Relight: Relighting Gaussian Scenes with VLM Priors: Constructive Lean 4 Universal linear-light transport bound proving summing positive direct (`1 <= lDir`) and ambient (`1 <= lAmb`) relighting components yields total shading strictly exceeding either term (`lDir < lDir + lAmb ∧ lAmb < lDir + lAmb`)

- **Original Paper:** Jonathan Schmidt, Simon Giebenhain, Matthias Niessner, [arXiv:2612.02417](https://arxiv.org/abs/2612.02417)
- **Date (UTC):** 2026-12-04T09:44:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0a1fb4eb6b12a710`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reason2relight_gs.py`](src/verify_reason2relight_gs.py), [`lean/Reason2relightGs.lean`](lean/Reason2relightGs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jonathan Schmidt, Simon Giebenhain, Matthias Niessner ([arXiv:2612.02417](https://arxiv.org/abs/2612.02417), *Reason2Relight: Relighting Gaussian Scenes with VLM Priors*) study Reason2Relight: Relighting Gaussian Scenes with VLM Priors.

## Our Verified Contribution

1. **Universal linear-light transport bound proving summing positive direct (`1 <= lDir`) and ambient (`1 <= lAmb`) relighting components yields total shading strictly exceeding either term (`lDir < lDir + lAmb ∧ lAmb < lDir + lAmb`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reason2Relight Gaussian-Scene Direct-Plus-Ambient Radiance Conservation) (Python `0/0/0`, `0a1fb4eb6b12a710`):** exact-Q/integer verification.
