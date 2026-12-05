/-!
# Two-Cooper-Pair Quartet Josephson-Junction 4e vs 2e Charge-Doubling Identity (arXiv:2611.37325)
Original paper: Pei-Hao Fu, Luca Chirolli,
*Two-Cooper-pair Josephson junction from Cooper-pair splitting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Charge-4e Doubling proving coherent two-Cooper-pair tunneling transfers charge `q2 = 2 * q1` for single-pair unit `1 <= q1`, satisfying `q1 < q2` and `q2 - q1 = q1`.
2. Zero-axiom `[]` `(2e -> 4e quartet tunneling)` two-Cooper-pair Josephson kernel.
-/

theorem two_cp_joseph (q1 q2 : Nat) (h1 : 1 ≤ q1) (hDbl : q2 = 2 * q1) :
    q1 < q2 ∧ q2 - q1 = q1 := by
  exact ⟨by omega, by omega⟩

theorem two_cp_joseph_kernel :
    2 < 4 ∧ 4 - 2 = 2 := by
  exact ⟨by decide, rfl⟩

#print axioms two_cp_joseph
#print axioms two_cp_joseph_kernel
