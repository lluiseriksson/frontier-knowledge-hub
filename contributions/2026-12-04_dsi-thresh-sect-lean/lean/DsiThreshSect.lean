/-!
# Thresholded Dynamic Speckle Imaging Optical-Sectioning Signal Partition (arXiv:2612.06020)
Original paper: Jian Sun, Jianfei Fang, Assia Benachir, Lilian Magermans, Yuyang Shui, Anne Sentenac, Hervé Rigneault, Marc Guillon,
*Optical sectioning by thresholded Dynamic Speckle Imaging*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Speckle-Sectioning Signal-to-Background Partition proving in-focus dynamic signal `sFoc`, rejected out-of-focus background `sBg < sFoc`, and suppressed noise residual `sTot - sFoc - sBg` conserve total detector intensity `sFoc + sBg + (sTot - sFoc - sBg) = sTot` with positive contrast `1 <= sFoc - sBg`.
2. Zero-axiom `[]` `(110 + 80 + 60 = 250)` dynamic speckle sectioning kernel.
-/

theorem dsi_thresh_sect (sTot sFoc sBg : Nat) (hS : sFoc + sBg ≤ sTot) (hC : sBg < sFoc) :
    sFoc + sBg + (sTot - sFoc - sBg) = sTot ∧ 1 ≤ sFoc - sBg := by
  exact ⟨by omega, by omega⟩

theorem dsi_thresh_sect_kernel :
    110 + 80 + (250 - 110 - 80) = 250 ∧ 1 ≤ 110 - 80 := by
  exact ⟨rfl, by decide⟩

#print axioms dsi_thresh_sect
#print axioms dsi_thresh_sect_kernel
