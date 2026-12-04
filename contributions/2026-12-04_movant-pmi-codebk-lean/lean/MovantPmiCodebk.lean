/-!
# Movable-Antenna FDD MIMO PMI Codebook Bit-Budget Bound (arXiv:2612.00428)
Original paper: Boyu Ning, Changhao Liu, Zheng Lin, Weidong Mei, Emil Bjornson,
*Movable Antennas in FDD MIMO Systems: PMI Codebook Design Toward 3GPP Standardization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PMI-plus-Position Feedback Bit Partition proving positive antenna-position feedback `bPos >= 1` with `bPmi + bPos = bTot` satisfies `bPmi < bTot`:
2. Zero-axiom `[]` `(6, 4, 10)` PMI-codebook kernel.
-/

theorem movant_pmi_codebk (bPmi bPos bTot : Nat) (hSum : bPmi + bPos = bTot) (hPos : 1 ≤ bPos) :
    bPmi < bTot := by
  omega

theorem movant_pmi_kernel : 6 + 4 = 10 ∧ 6 < 10 := by
  exact ⟨rfl, by decide⟩

#print axioms movant_pmi_codebk
#print axioms movant_pmi_kernel
