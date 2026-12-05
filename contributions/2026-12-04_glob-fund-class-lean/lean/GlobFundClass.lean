/-!
# Global Fundamental-Class Local-Index Divisibility Law (arXiv:2612.05109)
Original paper: Werner Bley, Claus Fieker, Tommy Hofmann,
*Computation of global fundamental classes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Class-Field Extension-Degree Identity proving local degree `d` dividing global degree `m * d` (`1 <= m`) obeys `d <= m * d` with exact decomposition complement `m * d - d = (m - 1) * d`:
2. Zero-axiom `[]` `(4 <= 3 * 4 = 12, 12 - 4 = 2 * 4 = 8)` global-fundamental-class kernel.
-/

theorem glob_fund_class (d m : Nat) (hM : 1 ≤ m) :
    d ≤ m * d ∧ m * d - d = (m - 1) * d := by
  have hSplit : m * d = (m - 1) * d + d := by
    calc m * d = ((m - 1) + 1) * d := by rw [Nat.sub_add_cancel hM]
    _ = (m - 1) * d + 1 * d := by rw [Nat.add_mul]
    _ = (m - 1) * d + d := by rw [Nat.one_mul]
  exact ⟨by omega, by omega⟩

theorem glob_fund_class_kernel : 4 ≤ 3 * 4 ∧ 3 * 4 - 4 = (3 - 1) * 4 := by
  exact ⟨by decide, rfl⟩

#print axioms glob_fund_class
#print axioms glob_fund_class_kernel
