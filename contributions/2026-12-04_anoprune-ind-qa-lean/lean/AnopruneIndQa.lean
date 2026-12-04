/-!
# AnoPrune Normality-Guided Industrial-Anomaly Token Pruning Attention Savings (arXiv:2612.05432)
Original paper: Soohwan So, Hongyeob Kim, Inpyo Song, Jangwon Lee, Sungeun Hong,
*AnoPrune: Training-Free Normality-Guided Token Pruning for Industrial Anomaly QA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Normality-Pruning Quadratic Savings proving pruning `nNorm >= 1` normal-background tokens (`nKeep + nNorm = nTot`) strictly cuts self-attention cost `nKeep * nKeep < nTot * nTot`:
2. Zero-axiom `[]` `(80, 176, 256)` AnoPrune kernel.
-/

theorem anoprune_ind_qa (nKeep nNorm nTot : Nat)
    (hPart : nKeep + nNorm = nTot) (hPr : 1 ≤ nNorm) :
    nKeep < nTot ∧ nKeep * nKeep < nTot * nTot := by
  have hLt : nKeep < nTot := by omega
  have h1 : nKeep * nKeep ≤ nKeep * nTot := Nat.mul_le_mul_left nKeep (by omega)
  have h2 : nKeep * nTot < nTot * nTot := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, Nat.lt_of_le_of_lt h1 h2⟩

theorem anoprune_kernel : 80 + 176 = 256 ∧ 80 * 80 < 256 * 256 := by
  exact ⟨rfl, by decide⟩

#print axioms anoprune_ind_qa
#print axioms anoprune_kernel
