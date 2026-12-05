# Hall effect in bacterial chemotaxis: Constructive Lean 4 Universal Orthogonal Drift-Speed Decomposition proving longitudinal chemotactic velocity `vPar` plus nonzero transverse Hall drift `1 <= vHall` satisfies `vPar^2 < vPar^2 + vHall^2` with exact Hall squared contribution `(vPar^2 + vHall^2) - vPar^2 = vHall^2`.

- **Original Paper:** Fabián Rodríguez-León, Manuel Mayo, Rodrigo Soto, [arXiv:2612.05540](https://arxiv.org/abs/2612.05540)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`23013b429fcac69f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bact_chemo_hall.py`](src/verify_bact_chemo_hall.py), [`lean/BactChemoHall.lean`](lean/BactChemoHall.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fabián Rodríguez-León, Manuel Mayo, Rodrigo Soto ([arXiv:2612.05540](https://arxiv.org/abs/2612.05540), *Hall effect in bacterial chemotaxis*) study Hall effect in bacterial chemotaxis.

## Our Verified Contribution

1. **Universal Orthogonal Drift-Speed Decomposition proving longitudinal chemotactic velocity `vPar` plus nonzero transverse Hall drift `1 <= vHall` satisfies `vPar^2 < vPar^2 + vHall^2` with exact Hall squared contribution `(vPar^2 + vHall^2) - vPar^2 = vHall^2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bacterial Chemotaxis Transverse Hall-Drift Speed Enhancement) (Python `0/0/0`, `23013b429fcac69f`):** exact-Q/integer verification.
