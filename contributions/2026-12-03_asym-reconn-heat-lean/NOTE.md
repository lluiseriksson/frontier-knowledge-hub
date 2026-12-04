# Electron and ion heating and the energy partition in asymmetric antiparallel magnetic reconnection: Constructive Lean 4 Universal plasma heating-budget partition proving total reconnection thermal energy `dTe + dTi` bounds both electron (`dTe <= dTe + dTi`) and ion (`dTi <= dTe + dTi`) increments, and strictly exceeds electron heating whenever ions heat (`1 <= dTi`)

- **Original Paper:** Alexandra Abova-Volkova, P. A. Cassak, C. C. Haggerty, M. A. Shay, [arXiv:2612.00889](https://arxiv.org/abs/2612.00889)
- **Date (UTC):** 2026-12-04T07:17:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1a0e02d77cbc8ce5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_asym_reconn_heat.py`](src/verify_asym_reconn_heat.py), [`lean/AsymReconnHeat.lean`](lean/AsymReconnHeat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexandra Abova-Volkova, P. A. Cassak, C. C. Haggerty, M. A. Shay ([arXiv:2612.00889](https://arxiv.org/abs/2612.00889), *Electron and ion heating and the energy partition in asymmetric antiparallel magnetic reconnection*) study Electron and ion heating and the energy partition in asymmetric antiparallel magnetic reconnection.

## Our Verified Contribution

1. **Universal plasma heating-budget partition proving total reconnection thermal energy `dTe + dTi` bounds both electron (`dTe <= dTe + dTi`) and ion (`dTi <= dTe + dTi`) increments, and strictly exceeds electron heating whenever ions heat (`1 <= dTi`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Asymmetric Magnetic Reconnection Electron-Ion Heating Partition Bound) (Python `0/0/0`, `1a0e02d77cbc8ce5`):** exact-Q/integer verification.
