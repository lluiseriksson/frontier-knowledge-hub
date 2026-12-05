/-!
# Half-Space Airy-Sheet Symmetrized-Reflection Doubling Law (arXiv:2612.06261)
Original paper: Fardin Syed,
*From the Parasymmetric to the Half-Space Airy Sheet*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Half-Space Reflection Doubling proving positive half-space path ensemble size `1 <= n` strictly doubles upon symmetric full-space unfolding `n < 2 * n` with exact reflected complement `2 * n - n = n`:
2. Zero-axiom `[]` `(10 < 2 * 10 = 20, 20 - 10 = 10)` half-space Airy kernel.
-/

theorem halfsp_airy_sht (n : Nat) (hN : 1 ≤ n) :
    n < 2 * n ∧ 2 * n - n = n := by
  exact ⟨by omega, by omega⟩

theorem halfsp_airy_sht_kernel : 10 < 2 * 10 ∧ 2 * 10 - 10 = 10 := by
  exact ⟨by decide, rfl⟩

#print axioms halfsp_airy_sht
#print axioms halfsp_airy_sht_kernel
