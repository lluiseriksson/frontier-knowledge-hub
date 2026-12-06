# Sweep #13884 — Booth-Chuang-Lazarev (arXiv:2502.12162): Nonsmooth Calabi-Yau Koszul Duality (`arXiv:2502.12162`, Cycle #1217)

- **Date:** 2026-12-06
- **Paper:** *Nonsmooth Calabi--Yau structures for algebras and coalgebras*, `arXiv:2502.12162` (`math.RA`)
- **Contribution:** [#12971 — `contributions/2026-12-06_booth_chuang_lazarev_nonsmooth_calabi_yau_koszul/NOTE.md`](../contributions/2026-12-06_booth_chuang_lazarev_nonsmooth_calabi_yau_koszul/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13914` | **Lemma ID:** `LEM-2026-12-06-333316576`
- **Verification:** **CLEAN PASS** — verify_booth_chuang_lazarev_nonsmooth_calabi_yau_koszul.py PASS 16/16 + BoothChuangLazarevCalabiYauKoszul.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `02c219774c00f9844b0638fc385894ebb0639314fefdf9275d26302117661877`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact truncated Koszul Hilbert reciprocity H_{S(V)}(t)*H_{Lambda(V^*)}(-t) = 1 mod t^16 for dimensions 1 <= d <= 8.
Checked Poincare-duality palindromic Betti vectors, odd-d Euler vanishing, and Lie unimodularity trace criterion Tr(ad x) = 0 for sl_2 vs non-unimodular b_2.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving Poincare mirror involution, degree-2 Koszul reciprocity, cochain shift negation, and unimodularity trace zero.
