# Quasi-Regular Representations & Subgroup Conjugates: 100% Zero-Axiom Lean 4 Conjugate Subgroups, Finite Conjugate Intersections & Normal-Core Maximality

- **Original Paper:** Jeremy B. Hume, [arXiv:2612.01690](https://arxiv.org/abs/2612.01690)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`20014ba1c4dd84c9`), Lean 4.36.0 `3/3` (**ALL 3 AXIOM-FREE `[]`!**)
- **Files:** [`src/verify_quasiregular_core.py`](src/verify_quasiregular_core.py), [`lean/QuasiregularCore.lean`](lean/QuasiregularCore.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jeremy B. Hume ([arXiv:2612.01690](https://arxiv.org/abs/2612.01690), *Quasi-regular representations, algebraic covers, and singular ideals*) characterizes weak containment of left regular representations in quasi-regular representations of subgroups via finite limits of subgroup conjugates.

## Our Verified Contribution

1. **100% Zero-Axiom (`[]`) Group-Theoretic Conjugate & Normal-Core Metatheory (Lean 4 `3/3`, ALL 3 AXIOM-FREE `[]`!):** Over ANY abstract group `Grp G` and subgroup `H`: (a) every conjugate `g H g⁻¹` is a subgroup (`[]`); (b) `NormalCore S H = ⋂_{g ∈ G} g H g⁻¹` is a normal subgroup contained in `H`, and contains EVERY normal subgroup `N ⊆ H` (`[]`); and (c) every finite conjugate intersection `⋂_{g ∈ gs} g H g⁻¹` is a subgroup containing `NormalCore S H` (`[]`).
2. **202-Check Finite-Group Conjugate & Core-Free Audit (Python `0/0/0`):** Audits 182 subgroup conjugates and 20 normal-core maximality checks across `S_3`, `D_4`, and `A_4`, certifying 14 nontrivial core-free subgroup witnesses.
