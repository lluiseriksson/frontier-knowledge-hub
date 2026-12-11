# Sweep #30397 — Groups with Property (T) and the Zimmer program (`arXiv:2612.17293`, Cycle #3491)

- **Date:** 2026-12-11
- **Paper:** *Groups with Property (T) and the Zimmer program*, `arXiv:2612.17293` (`Dynamical Systems (math.DS); Differential Geometry (math.DG); Group Theory (math.GR)`)
- **Contribution:** [#27246 — `contributions/2026-12-11_zimmer_property_t_conjecture/NOTE.md`](../contributions/2026-12-11_zimmer_property_t_conjecture/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30302` | **Verifier SHA-256:** `27868e30298903ed7da6972c114e9ff1b5e9bee347ea7384be4db42d014b3ddd`
- **Verification:** **CLEAN PASS** — `python -W error verify_zimmer_property_t_conjecture.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ZimmerPropertyTConjecture.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Zimmer-program suites confirming C^r regularity thresholds, SO(2) local metric norm preservation, and Lie algebra representation dimension gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including metric_norm_invariant_so2, surface_regularity_threshold_nine, and sp_k1_rank2_bound_12 (ALL_ZERO_BAD)
