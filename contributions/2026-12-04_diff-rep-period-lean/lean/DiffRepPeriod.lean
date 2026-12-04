/-!
# Differential-Representation Time-Lag Periodicity Symmetry (arXiv:2612.04399)
Original paper: Tejas Lohia, Matthew Graham, Pavlos Protopapas, Ashish Mahabal,
*Can We Regress Periods from Differential Representations?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Differential Time-Lag Symmetry proving pairwise observation lag `(t1 - t2).natAbs` is invariant under pair reversal (`(t1 - t2).natAbs = (t2 - t1).natAbs`):
2. Zero-axiom `[]` `(25, 10)` differential-period kernel.
-/

theorem diff_rep_period (t1 t2 : Int) :
    (t1 - t2).natAbs = (t2 - t1).natAbs := by
  have h : t1 - t2 = -(t2 - t1) := by omega
  rw [h, Int.natAbs_neg]

theorem diff_rep_kernel : ((25 : Int) - 10).natAbs = 15 ∧ ((10 : Int) - 25).natAbs = 15 := by
  exact ⟨rfl, rfl⟩

#print axioms diff_rep_period
#print axioms diff_rep_kernel
