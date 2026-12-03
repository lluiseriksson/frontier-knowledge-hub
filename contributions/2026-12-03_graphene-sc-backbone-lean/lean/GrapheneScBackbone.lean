/-!
# Graphene Backbone for Disordered Superconductors: Parallel Resistance Reduction (arXiv:2612.02399)
Original paper: Ron Nordman, Irina Volotsenko, Partha Sarathi Banerjee, Boris Minkovich, Ilya Goykhman, et al.,
*Graphene as a Backbone for Global Phase Coherence in Disordered Superconductors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal parallel hybrid-sheet resistance reduction theorem (`R_hyb = R1 * R2 / (R1 + R2)`):
   for ANY positive InO resistance `R1 > 0` and graphene-backbone resistance `R2 > 0`, proves
   cleared-denominator strict inequalities:
   `R1 * R2 < R1 * (R1 + R2)` (`R_hyb < R1`) AND `R1 * R2 < R2 * (R1 + R2)` (`R_hyb < R2`)!
2. Zero-axiom `[]` `(R1 = 1000, R2 = 250 -> R_hyb = 200 < 250 < 1000)` kernel.
-/

theorem parallel_sheet_resistance_reduction_universal (R1 R2 : Nat)
    (h1 : 0 < R1) (h2 : 0 < R2) :
    R1 * R2 < R1 * (R1 + R2) ∧ R1 * R2 < R2 * (R1 + R2) := by
  have ha : R1 * R2 < R1 * (R1 + R2) := Nat.mul_lt_mul_of_pos_left (by omega) h1
  have hb : R2 * R1 < R2 * (R1 + R2) := Nat.mul_lt_mul_of_pos_left (by omega) h2
  rw [Nat.mul_comm R2 R1] at hb
  exact ⟨ha, hb⟩

theorem graphene_sc_backbone_kernel :
    (1000 * 250 / (1000 + 250) = 200) ∧ (200 < 250) ∧ (250 < 1000) :=
  ⟨rfl, by decide, by decide⟩

#print axioms parallel_sheet_resistance_reduction_universal
#print axioms graphene_sc_backbone_kernel
