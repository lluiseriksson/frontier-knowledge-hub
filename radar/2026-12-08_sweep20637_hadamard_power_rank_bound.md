# Sweep #20637 — Post-training LLMs could have parameter updates with power-law decayed spectra under Hadamard division (`arXiv:2612.11315`, Cycle #2185)

- **Date:** 2026-12-08
- **Paper:** *Post-training LLMs could have parameter updates with power-law decayed spectra under Hadamard division*, `arXiv:2612.11315` (`LLM Post-Training Hadamard Ranks & Spectral Bounds (cs.LG, cs.AI)`)
- **Contribution:** [#18851 — `contributions/2026-12-08_hadamard_power_rank_bound/NOTE.md`](../contributions/2026-12-08_hadamard_power_rank_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20667` | **Verifier SHA-256:** `2ce3aa20e655b5294d29995fc4d32cc77e50110f4160ee25d5285f96c8a9ac2d`
- **Verification:** **CLEAN PASS** — `python -W error verify_hadamard_power_rank_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HadamardPowerRankBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q matrix rank factorizations checking Hadamard product and k-th power rank upper bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including symRank2X2_step, symRank2X2_le_two_sq, and hadUpdate_recover (ALL_ZERO_BAD)
