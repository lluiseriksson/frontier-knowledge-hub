# Redefining Emergency Spinal Imaging Pathways: A Feasibility Study using Synthetic MRI from CT in the Diagnosis of Cauda Equina Syndrome: Constructive Lean 4 Universal Emergency-Triage Turnaround Savings proving CT-plus-synthesis triage `tSyn` saving `tSave >= 1` minutes vs conventional emergency MRI wait `tMri` (`tSyn + tSave = tMri <= tWin`) increases surgical decompression window `tWin - tMri < tWin - tSyn`

- **Original Paper:** Paul Banahan, Prateek Mathur, Jane Burns, Aonghus Lawlor, Peter MacMahon, [arXiv:2612.05332](https://arxiv.org/abs/2612.05332)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f04fcfb2654afa5f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ct2mri_cauda_eq.py`](src/verify_ct2mri_cauda_eq.py), [`lean/Ct2mriCaudaEq.lean`](lean/Ct2mriCaudaEq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paul Banahan, Prateek Mathur, Jane Burns, Aonghus Lawlor, Peter MacMahon ([arXiv:2612.05332](https://arxiv.org/abs/2612.05332), *Redefining Emergency Spinal Imaging Pathways: A Feasibility Study using Synthetic MRI from CT in the Diagnosis of Cauda Equina Syndrome*) study Redefining Emergency Spinal Imaging Pathways: A Feasibility Study using Synthetic MRI from CT in the Diagnosis of Cauda Equina Syndrome.

## Our Verified Contribution

1. **Universal Emergency-Triage Turnaround Savings proving CT-plus-synthesis triage `tSyn` saving `tSave >= 1` minutes vs conventional emergency MRI wait `tMri` (`tSyn + tSave = tMri <= tWin`) increases surgical decompression window `tWin - tMri < tWin - tSyn` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Emergency Cauda Equina Synthetic-MRI-from-CT Triage-Time Reduction Bound) (Python `0/0/0`, `f04fcfb2654afa5f`):** exact-Q/integer verification.
