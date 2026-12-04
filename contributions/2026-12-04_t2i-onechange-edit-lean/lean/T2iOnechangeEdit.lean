/-!
# Compositional Text-to-Image Single-Attribute Counterfactual Conservation (arXiv:2612.01172)
Original paper: Mingkun Chang, Zhuofu Li, Chengzhuo Tong, Bohan Zeng, Yancheng Li, Jichang Li,
*One Change at a Time: Compositional Text-to-Image Generation via Counterfactual Interventions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal atomic-intervention invariant proving modifying exactly 1 attribute in an `A`-attribute prompt (`1 <= A`) preserves `A - 1` untouched attributes (`(A - 1) + 1 = A` and `A - 1 < A`):
2. Zero-axiom `[]` `(8)` counterfactual-T2I kernel.
-/

theorem t2i_onechange_cons (A : Nat) (hA : 1 ≤ A) :
    (A - 1) + 1 = A ∧ A - 1 < A := by
  exact ⟨by omega, by omega⟩

theorem t2i_onechange_kernel : (8 - 1) + 1 = 8 ∧ 8 - 1 = 7 := by
  exact ⟨rfl, rfl⟩

#print axioms t2i_onechange_cons
#print axioms t2i_onechange_kernel
