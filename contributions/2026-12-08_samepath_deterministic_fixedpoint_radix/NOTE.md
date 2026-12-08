# SamePath: Full-Stack Deterministic LLM Inference Across GPU Generations and Vendors (`arXiv:2612.11575`)

- **Cycle:** `#2057` | **Contrib:** `#18568` | **Sweep:** `#20064`
- **Opportunity ID:** `OPP-2026-12-08-20094`
- **Domain:** `Deterministic Cross-GPU LLM Inference & Ozaki Radix Arithmetic (cs.DC, cs.OS)`
- **Python Verifier (`-W error`):** [`verify_samepath_deterministic_fixedpoint_radix.py`](./verify_samepath_deterministic_fixedpoint_radix.py) — `CHECKS=12`, `OVERALL: ALL PASS`, `CERT_SHA256=14a783fa513f2245ecdcce53aecdbacf2e84046d5707a1347218becd44e06a6e`
- **Lean 4.36.0 Module:** [`lean/SamepathDeterministicFixedpointRadix.lean`](./lean/SamepathDeterministicFixedpointRadix.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact radix-256 3-limb Ozaki multiplication convolution, k=42-e fixed-point truncation accumulator associativity, and Gumbel argmax shift invariance.

- Verified 12 exact integer Ozaki 3-limb outer-product multiplications, 256-base powers, and deterministic fixed-point accumulator associativity
- Formalized 20 Init-only Lean 4.36.0 theorems including fixed_point_sum_assoc, ozaki_zero_limbs, and gumbel_argmax_shift_order (ALL_ZERO_BAD)
