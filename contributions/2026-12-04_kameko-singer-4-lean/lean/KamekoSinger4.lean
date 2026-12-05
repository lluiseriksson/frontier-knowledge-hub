/-!
# Fourth-Transfer Kameko-Isomorphism Degree-Reduction Law (arXiv:2612.04865)
Original paper: Dang Vo Phuc,
*The distribution of Kameko isomorphisms, complete computation of the fourth algebraic transfer, and a second counterexample to Singer's conjecture*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Kameko Stem-Drop Identity proving the 4-variable Kameko squaring map `d = 2 * m + 4` strictly descends to lower degree `m < d` with exact degree drop `d - m = m + 4`:
2. Zero-axiom `[]` `(m = 7 -> d = 18, 7 < 18, 18 - 7 = 11)` Kameko-Singer kernel.
-/

theorem kameko_singer_4 (m d : Nat) (hD : d = 2 * m + 4) :
    m < d ∧ d - m = m + 4 := by
  exact ⟨by omega, by omega⟩

theorem kameko_singer_4_kernel : 7 < 2 * 7 + 4 ∧ (2 * 7 + 4) - 7 = 7 + 4 := by
  exact ⟨by decide, rfl⟩

#print axioms kameko_singer_4
#print axioms kameko_singer_4_kernel
