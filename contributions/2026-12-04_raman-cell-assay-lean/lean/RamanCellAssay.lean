/-!
# Raman-Guided Cell-Culture Selective-Assay Wet-Lab Cost Savings Bound (arXiv:2612.05477)
Original paper: Johnny Peng, Thanh Tung Khuat, Ellen Otte, Katarzyna Musial, Bogdan Gabrys,
*Raman-Guided Assay Selection for Cell Culture Monitoring and Batch-Record Reconstruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Selective-Assay Savings proving replacing `nSkip >= 1` destructive offline assays (`nSel + nSkip = nFull`) with inline Raman spectroscopy strictly lowers wet-lab assay cost `nSel * cAssay < nFull * cAssay` for `cAssay >= 1`:
2. Zero-axiom `[]` `(nSel = 12, nSkip = 36, nFull = 48, cAssay = 50)` Raman-assay kernel.
-/

theorem raman_cell_assay (nSel nSkip nFull cAssay : Nat)
    (hPart : nSel + nSkip = nFull) (hSk : 1 ≤ nSkip) (hC : 1 ≤ cAssay) :
    nSel < nFull ∧ nSel * cAssay < nFull * cAssay := by
  have hLt : nSel < nFull := by omega
  have hMul : nSel * cAssay < nFull * cAssay := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem raman_cell_kernel : 12 + 36 = 48 ∧ 12 * 50 < 48 * 50 := by
  exact ⟨rfl, by decide⟩

#print axioms raman_cell_assay
#print axioms raman_cell_kernel
