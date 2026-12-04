# Looking Is Not Grounding: Better-Localized Attention Does Not Ensure Grounded VLM Behavior: Constructive Lean 4 Universal attention-behavior gap equivalence proving that among `a` localized attention hits (`g <= a` genuinely grounded answers), localized attention guarantees grounded behavior (`a - g = 0`) IFF ignored-evidence cases vanish (`g = a`)

- **Original Paper:** Alexander Brady, Tim Eilers, Junling Wang, Mubashara Akhtar, [arXiv:2612.03353](https://arxiv.org/abs/2612.03353)
- **Date (UTC):** 2026-12-04T04:51:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5703023e6a16a017`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_look_not_ground.py`](src/verify_look_not_ground.py), [`lean/LookNotGround.lean`](lean/LookNotGround.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Brady, Tim Eilers, Junling Wang, Mubashara Akhtar ([arXiv:2612.03353](https://arxiv.org/abs/2612.03353), *Looking Is Not Grounding: Better-Localized Attention Does Not Ensure Grounded VLM Behavior*) study Looking Is Not Grounding: Better-Localized Attention Does Not Ensure Grounded VLM Behavior.

## Our Verified Contribution

1. **Universal attention-behavior gap equivalence proving that among `a` localized attention hits (`g <= a` genuinely grounded answers), localized attention guarantees grounded behavior (`a - g = 0`) IFF ignored-evidence cases vanish (`g = a`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VLM Looking-Is-Not-Grounding Attention-vs-Behavior Dissociation Identity) (Python `0/0/0`, `5703023e6a16a017`):** exact-Q/integer verification.
