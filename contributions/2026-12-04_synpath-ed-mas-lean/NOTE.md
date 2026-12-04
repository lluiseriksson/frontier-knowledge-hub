# SynPath-MAS: Multi-Agent Generation of Patient-Specific Clinical Pathways After Emergency Department Admission: Constructive Lean 4 Universal clinical-pathway timing conservation proving triage, diagnostic workup, and intervention durations (`tTri + tDiag + tTrt = tLOS`) bound every individual ED phase (`tTri <= tLOS ∧ tDiag <= tLOS ∧ tTrt <= tLOS`)

- **Original Paper:** Jingyao Cai, Bao Huarui, William Poulett, Jonathan Pearson, Xiaowan Li, Xiaosong Yang, [arXiv:2612.01897](https://arxiv.org/abs/2612.01897)
- **Date (UTC):** 2026-12-04T09:44:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`084ce1c830fbec98`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_synpath_ed_mas.py`](src/verify_synpath_ed_mas.py), [`lean/SynpathEdMas.lean`](lean/SynpathEdMas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jingyao Cai, Bao Huarui, William Poulett, Jonathan Pearson, Xiaowan Li, Xiaosong Yang ([arXiv:2612.01897](https://arxiv.org/abs/2612.01897), *SynPath-MAS: Multi-Agent Generation of Patient-Specific Clinical Pathways After Emergency Department Admission*) study SynPath-MAS: Multi-Agent Generation of Patient-Specific Clinical Pathways After Emergency Department Admission.

## Our Verified Contribution

1. **Universal clinical-pathway timing conservation proving triage, diagnostic workup, and intervention durations (`tTri + tDiag + tTrt = tLOS`) bound every individual ED phase (`tTri <= tLOS ∧ tDiag <= tLOS ∧ tTrt <= tLOS`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SynPath-MAS Emergency-Department Clinical-Pathway Length-of-Stay Budget) (Python `0/0/0`, `084ce1c830fbec98`):** exact-Q/integer verification.
