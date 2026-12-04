# ExAb-OPT: Reducing Exact-Payload Exposure in LLM-Based Optimization through Executable Abstraction: Constructive Lean 4 Universal Payload-Shielding Bound proving shielding `nShield >= 1` proprietary optimization parameters behind executable abstractions (`nExp + nShield = nTot`) strictly reduces LLM-exposed payload `nExp < nTot ∧ nTot - nExp = nShield`

- **Original Paper:** Zezhen Ding, Tianlong Chen, Jiheng Zhang, [arXiv:2612.05290](https://arxiv.org/abs/2612.05290)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ceb657b49f1c3163`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_exab_opt_priv.py`](src/verify_exab_opt_priv.py), [`lean/ExabOptPriv.lean`](lean/ExabOptPriv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zezhen Ding, Tianlong Chen, Jiheng Zhang ([arXiv:2612.05290](https://arxiv.org/abs/2612.05290), *ExAb-OPT: Reducing Exact-Payload Exposure in LLM-Based Optimization through Executable Abstraction*) study ExAb-OPT: Reducing Exact-Payload Exposure in LLM-Based Optimization through Executable Abstraction.

## Our Verified Contribution

1. **Universal Payload-Shielding Bound proving shielding `nShield >= 1` proprietary optimization parameters behind executable abstractions (`nExp + nShield = nTot`) strictly reduces LLM-exposed payload `nExp < nTot ∧ nTot - nExp = nShield` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ExAb-OPT Executable-Abstraction Payload-Exposure Reduction Bound) (Python `0/0/0`, `ceb657b49f1c3163`):** exact-Q/integer verification.
