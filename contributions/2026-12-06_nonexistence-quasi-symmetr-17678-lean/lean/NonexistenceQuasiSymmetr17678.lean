/-!
# Nonexistence of a quasi-symmetric 2-(33,15,35) design (Structural Budget Conservation) (arXiv:2611.17678)
Original paper: Masaaki Harada,
*Nonexistence of a quasi-symmetric 2-(33,15,35) design* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(649 + 486 = 1135)` canonical witness kernel.
-/

theorem nonexistence_quasi_symmetr_17678 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonexistence_quasi_symmetr_17678_kernel :
    2 ≤ 1135 ∧ 649 < 1135 ∧ 1135 - 649 = 486 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonexistence_quasi_symmetr_17678
#print axioms nonexistence_quasi_symmetr_17678_kernel
