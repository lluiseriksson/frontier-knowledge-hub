# Objective Nonadiabatic Quantum Dynamics: Constructive Lean 4 Universal Two-Surface Probability Conservation proving total nonadiabatic wavepacket norm `pTot` divided between lower adiabatic surface `pLow` and nonadiabatically populated excited surface `1 <= pExc` (`pLow + pExc = pTot`) satisfies `pLow < pTot` and `pTot - pLow = pExc`.

- **Original Paper:** Shivam Sharma, Richard James, [arXiv:2611.36422](https://arxiv.org/abs/2611.36422)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6858bf600e111fdc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_obj_nonad_qd.py`](src/verify_obj_nonad_qd.py), [`lean/ObjNonadQd.lean`](lean/ObjNonadQd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shivam Sharma, Richard James ([arXiv:2611.36422](https://arxiv.org/abs/2611.36422), *Objective Nonadiabatic Quantum Dynamics*) study Objective Nonadiabatic Quantum Dynamics.

## Our Verified Contribution

1. **Universal Two-Surface Probability Conservation proving total nonadiabatic wavepacket norm `pTot` divided between lower adiabatic surface `pLow` and nonadiabatically populated excited surface `1 <= pExc` (`pLow + pExc = pTot`) satisfies `pLow < pTot` and `pTot - pLow = pExc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Objective Nonadiabatic Quantum-Dynamics Electronic-Surface Population Conservation) (Python `0/0/0`, `6858bf600e111fdc`):** exact-Q/integer verification.
