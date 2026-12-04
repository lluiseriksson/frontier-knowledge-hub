# Can Policy Structure Compensate for Simplified Training Environments in Autonomous Driving?: Constructive Lean 4 Universal simulator-throughput bound proving cheaper simplified-environment rollouts (`tSimp < tHigh`) strictly accelerate training across `1 <= E` driving episodes (`E * tSimp < E * tHigh`)

- **Original Paper:** Simon Idoko, Arun Kumar Singh, [arXiv:2612.02001](https://arxiv.org/abs/2612.02001)
- **Date (UTC):** 2026-12-04T09:44:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d4d5be64f41dbaee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ad_policy_struct.py`](src/verify_ad_policy_struct.py), [`lean/AdPolicyStruct.lean`](lean/AdPolicyStruct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simon Idoko, Arun Kumar Singh ([arXiv:2612.02001](https://arxiv.org/abs/2612.02001), *Can Policy Structure Compensate for Simplified Training Environments in Autonomous Driving?*) study Can Policy Structure Compensate for Simplified Training Environments in Autonomous Driving?.

## Our Verified Contribution

1. **Universal simulator-throughput bound proving cheaper simplified-environment rollouts (`tSimp < tHigh`) strictly accelerate training across `1 <= E` driving episodes (`E * tSimp < E * tHigh`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Autonomous-Driving Simplified-Simulator Training-Throughput Dominance) (Python `0/0/0`, `d4d5be64f41dbaee`):** exact-Q/integer verification.
