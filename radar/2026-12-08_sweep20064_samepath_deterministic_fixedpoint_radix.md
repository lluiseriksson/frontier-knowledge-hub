# Sweep #20064 — SamePath: Full-Stack Deterministic LLM Inference Across GPU Generations and Vendors (`arXiv:2612.11575`, Cycle #2057)

- **Date:** 2026-12-08
- **Paper:** *SamePath: Full-Stack Deterministic LLM Inference Across GPU Generations and Vendors*, `arXiv:2612.11575` (`Deterministic Cross-GPU LLM Inference & Ozaki Radix Arithmetic (cs.DC, cs.OS)`)
- **Contribution:** [#18568 — `contributions/2026-12-08_samepath_deterministic_fixedpoint_radix/NOTE.md`](../contributions/2026-12-08_samepath_deterministic_fixedpoint_radix/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20094` | **Verifier SHA-256:** `14a783fa513f2245ecdcce53aecdbacf2e84046d5707a1347218becd44e06a6e`
- **Verification:** **CLEAN PASS** — `python -W error verify_samepath_deterministic_fixedpoint_radix.py` -> `CHECKS=12`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SamepathDeterministicFixedpointRadix.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 12 exact integer Ozaki 3-limb outer-product multiplications, 256-base powers, and deterministic fixed-point accumulator associativity
- Formalized 20 Init-only Lean 4.36.0 theorems including fixed_point_sum_assoc, ozaki_zero_limbs, and gumbel_argmax_shift_order (ALL_ZERO_BAD)
