# Seeing through plasmoids: the hidden Petschek structure of fast magnetic reconnection: Constructive Lean 4 Universal Sub-Alfvenic Reconnection Inflow proving fast Petschek inflow rate `1 <= vRec` strictly below upstream Alfven speed `vAlf` (`vRec < vAlf`) yields positive sub-Alfvenic margin `1 ≤ vAlf - vRec`, `vAlf - vRec < vAlf`, and `(vAlf - vRec) + vRec = vAlf`.

- **Original Paper:** Anatoly Spitkovsky, [arXiv:2611.39037](https://arxiv.org/abs/2611.39037)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1d353230bdda6eae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_plasmoid_petsch.py`](src/verify_plasmoid_petsch.py), [`lean/PlasmoidPetsch.lean`](lean/PlasmoidPetsch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anatoly Spitkovsky ([arXiv:2611.39037](https://arxiv.org/abs/2611.39037), *Seeing through plasmoids: the hidden Petschek structure of fast magnetic reconnection*) study Seeing through plasmoids: the hidden Petschek structure of fast magnetic reconnection.

## Our Verified Contribution

1. **Universal Sub-Alfvenic Reconnection Inflow proving fast Petschek inflow rate `1 <= vRec` strictly below upstream Alfven speed `vAlf` (`vRec < vAlf`) yields positive sub-Alfvenic margin `1 ≤ vAlf - vRec`, `vAlf - vRec < vAlf`, and `(vAlf - vRec) + vRec = vAlf`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Plasmoid-Mediated Petschek Fast-Reconnection Inflow-vs-Alfven Speed Bound) (Python `0/0/0`, `1d353230bdda6eae`):** exact-Q/integer verification.
