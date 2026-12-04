# DiffDiag: Diffusion-Guided Symptom Inquiry for LLM-based Medical Consultation: Constructive Lean 4 Universal medical-inquiry efficiency proving reaching diagnosis in strictly fewer symptom questions (`tDiff < tBase`) across `1 <= P` consultations strictly reduces clinician-patient dialogue turns (`P * tDiff < P * tBase`)

- **Original Paper:** Jianlei Wang, Enming Wang, Kangjun Liu, Jiasheng Si, Hongjiao Guan, Muyun Yang, [arXiv:2612.00744](https://arxiv.org/abs/2612.00744)
- **Date (UTC):** 2026-12-04T12:05:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`92454463ccd56ed7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diffdiag_symp_turn.py`](src/verify_diffdiag_symp_turn.py), [`lean/DiffdiagSympTurn.lean`](lean/DiffdiagSympTurn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianlei Wang, Enming Wang, Kangjun Liu, Jiasheng Si, Hongjiao Guan, Muyun Yang ([arXiv:2612.00744](https://arxiv.org/abs/2612.00744), *DiffDiag: Diffusion-Guided Symptom Inquiry for LLM-based Medical Consultation*) study DiffDiag: Diffusion-Guided Symptom Inquiry for LLM-based Medical Consultation.

## Our Verified Contribution

1. **Universal medical-inquiry efficiency proving reaching diagnosis in strictly fewer symptom questions (`tDiff < tBase`) across `1 <= P` consultations strictly reduces clinician-patient dialogue turns (`P * tDiff < P * tBase`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DiffDiag Diffusion-Guided Symptom-Inquiry Turn Dominance) (Python `0/0/0`, `92454463ccd56ed7`):** exact-Q/integer verification.
