# TeamField: Reinforcement Learning for Humanoid Teams with Cooperative Motion Fields: Constructive Lean 4 Universal multi-humanoid state scaling proving adding one humanoid teammate of `1 <= J` actuated joints adds exact `J` cooperative control dimensions (`(R + 1) * J = R * J + J` and `R * J < (R + 1) * J`)

- **Original Paper:** Jinwoo Jang, Jaewon Lee, Mangyu Kong, Minsu Jeon, HyungGi Jo, Euntai Kim, [arXiv:2612.01924](https://arxiv.org/abs/2612.01924)
- **Date (UTC):** 2026-12-04T09:44:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8ad89162cdf131bc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_teamfield_humanoid.py`](src/verify_teamfield_humanoid.py), [`lean/TeamfieldHumanoid.lean`](lean/TeamfieldHumanoid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinwoo Jang, Jaewon Lee, Mangyu Kong, Minsu Jeon, HyungGi Jo, Euntai Kim ([arXiv:2612.01924](https://arxiv.org/abs/2612.01924), *TeamField: Reinforcement Learning for Humanoid Teams with Cooperative Motion Fields*) study TeamField: Reinforcement Learning for Humanoid Teams with Cooperative Motion Fields.

## Our Verified Contribution

1. **Universal multi-humanoid state scaling proving adding one humanoid teammate of `1 <= J` actuated joints adds exact `J` cooperative control dimensions (`(R + 1) * J = R * J + J` and `R * J < (R + 1) * J`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TeamField Cooperative Humanoid-Team Joint-DOF Scaling Step Law) (Python `0/0/0`, `8ad89162cdf131bc`):** exact-Q/integer verification.
