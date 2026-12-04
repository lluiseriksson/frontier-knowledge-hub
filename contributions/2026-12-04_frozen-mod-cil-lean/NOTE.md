# Frozen Task Modules as Router Views for Rehearsal-Free Class-Incremental Learning: Constructive Lean 4 Universal Frozen-Module Parameter-Isolation Conservation proving appending one new task module of size `pMod` to `t` frozen task modules (`t * pMod`) preserves all prior `t * pMod` frozen weights verbatim and grows total storage linearly `(t + 1) * pMod = t * pMod + pMod`

- **Original Paper:** Haeyong Kang, [arXiv:2612.05306](https://arxiv.org/abs/2612.05306)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02d7cc8b6e298498`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frozen_mod_cil.py`](src/verify_frozen_mod_cil.py), [`lean/FrozenModCil.lean`](lean/FrozenModCil.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haeyong Kang ([arXiv:2612.05306](https://arxiv.org/abs/2612.05306), *Frozen Task Modules as Router Views for Rehearsal-Free Class-Incremental Learning*) study Frozen Task Modules as Router Views for Rehearsal-Free Class-Incremental Learning.

## Our Verified Contribution

1. **Universal Frozen-Module Parameter-Isolation Conservation proving appending one new task module of size `pMod` to `t` frozen task modules (`t * pMod`) preserves all prior `t * pMod` frozen weights verbatim and grows total storage linearly `(t + 1) * pMod = t * pMod + pMod` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Frozen Task Modules Rehearsal-Free Class-Incremental Parameter-Isolation Bound) (Python `0/0/0`, `02d7cc8b6e298498`):** exact-Q/integer verification.
