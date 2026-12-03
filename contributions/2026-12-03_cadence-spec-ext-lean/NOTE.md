# Cadence: Regulating the Speculation Externality in LLM Serving: Constructive Lean 4 Universal Per-Step Delay-Cap Safety Invariant Across Arbitrary Request Batches

- **Original Paper:** Swapnil Gandhi, Christos Kozyrakis, [arXiv:2612.04294](https://arxiv.org/abs/2612.04294)
- **Date (UTC):** 2026-12-03T17:03:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`27b126c771c6ea99`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cadence_spec_ext.py`](src/verify_cadence_spec_ext.py), [`lean/CadenceSpecExt.lean`](lean/CadenceSpecExt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Swapnil Gandhi, Christos Kozyrakis ([arXiv:2612.04294](https://arxiv.org/abs/2612.04294), *Cadence: Regulating the Speculation Externality in LLM Serving*) regulate per-step speculative-decoding delay caps across batched LLM requests, cutting regression rate from 31.4% to 0.53% at 1.30x throughput.

## Our Verified Contribution

1. **Universal Per-Step Delay-Cap Safety Invariant Across Arbitrary Request Batches (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Headroom Cap & 59x Regression-Drop Audit (Python `0/0/0`, `27b126c771c6ea99`):** exact-Q/integer verification.
