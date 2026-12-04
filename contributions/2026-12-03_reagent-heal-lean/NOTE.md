# ReAgent: Closed-Loop Self-Healing for Open-Weight Tool-Calling Agents, from Structural Hallucinations to Decision Errors: Constructive Lean 4 Universal tool-agent reliability criterion proving total execution failure `eStruct + eDec` vanishes IFF both structural tool hallucinations (`eStruct = 0`) and downstream decision errors (`eDec = 0`) vanish

- **Original Paper:** Charlie Galvin, Katie Kitchen, Chiara Picardi, [arXiv:2612.02795](https://arxiv.org/abs/2612.02795)
- **Date (UTC):** 2026-12-04T04:51:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`944c8db88689fcb1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reagent_heal.py`](src/verify_reagent_heal.py), [`lean/ReagentHeal.lean`](lean/ReagentHeal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Charlie Galvin, Katie Kitchen, Chiara Picardi ([arXiv:2612.02795](https://arxiv.org/abs/2612.02795), *ReAgent: Closed-Loop Self-Healing for Open-Weight Tool-Calling Agents, from Structural Hallucinations to Decision Errors*) study ReAgent: Closed-Loop Self-Healing for Open-Weight Tool-Calling Agents, from Structural Hallucinations to Decision Errors.

## Our Verified Contribution

1. **Universal tool-agent reliability criterion proving total execution failure `eStruct + eDec` vanishes IFF both structural tool hallucinations (`eStruct = 0`) and downstream decision errors (`eDec = 0`) vanish (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ReAgent Closed-Loop Structural-and-Decision Tool-Error Null-Equivalence) (Python `0/0/0`, `944c8db88689fcb1`):** exact-Q/integer verification.
