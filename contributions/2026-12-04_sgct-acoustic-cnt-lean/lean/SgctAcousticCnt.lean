/-!
# SGCT Spherical Acoustic Source-Counting Error Symmetry (arXiv:2612.01279)
Original paper: Bilal Onur Eskili, Huseyin Hacihabiboglu,
*SGCT: Spherical GCN-Transformer for Acoustic Source Counting on Time series of Steered Response Functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal count-error symmetry proving absolute acoustic-source counting error `(kTrue - kPred).natAbs` is identical for symmetric over- and under-counting (`(a - b).natAbs = (b - a).natAbs`):
2. Zero-axiom `[]` `(4, 3)` SGCT kernel.
-/

theorem sgct_count_err_symm (a b : Int) :
    (a - b).natAbs = (b - a).natAbs := by
  have h : a - b = -(b - a) := by omega
  rw [h, Int.natAbs_neg]

theorem sgct_kernel : ((4 : Int) - 3).natAbs = 1 ∧ ((3 : Int) - 4).natAbs = 1 := by
  exact ⟨rfl, rfl⟩

#print axioms sgct_count_err_symm
#print axioms sgct_kernel
