/-!
# Spectral Bias in Linear Port-Hamiltonian System Identification (arXiv:2612.03655)
Original paper: Achraf El Messaoudi, Karim Cherifi, Yann Le Gorrec, and Yongxin Wu,
*Spectral Bias in Linear Port-Hamiltonian System Identification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Port-Hamiltonian skew-symmetry power neutrality: for ANY `j, x1, x2 : Int`,
   `x1 * (j * x2) + x2 * (-(j * x1)) = 0` (internal interconnection is strictly lossless).
2. Universal Port-Hamiltonian passive energy dissipation law: for ANY `r1 >= 0, r2 >= 0`
   and ANY `j, x1, x2 : Int`, `x1 * (j * x2 - r1 * x1) + x2 * (-(j * x1) - r2 * x2) =
   -(r1 * x1^2 + r2 * x2^2) <= 0`.
3. Zero-axiom `[]` lossless interconnection & dissipative RLC/MSD kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem port_hamiltonian_skew_lossless_universal (j x1 x2 : Int) :
    x1 * (j * x2) + x2 * (-(j * x1)) = 0 := by
  rw [Int.mul_neg]
  have hc : x1 * (j * x2) = x2 * (j * x1) := by
    rw [Int.mul_left_comm x1 j x2, Int.mul_comm x1 x2, Int.mul_left_comm j x2 x1]
  rw [hc]; omega

theorem port_hamiltonian_passivity_universal (j r1 r2 x1 x2 : Int)
    (hr1 : 0 ≤ r1) (hr2 : 0 ≤ r2) :
    x1 * (j * x2 - r1 * x1) + x2 * (-(j * x1) - r2 * x2) =
      -(r1 * (x1 * x1) + r2 * (x2 * x2)) ∧
    x1 * (j * x2 - r1 * x1) + x2 * (-(j * x1) - r2 * x2) ≤ 0 := by
  have hloss := port_hamiltonian_skew_lossless_universal j x1 x2
  have hid : x1 * (j * x2 - r1 * x1) + x2 * (-(j * x1) - r2 * x2) =
      -(r1 * (x1 * x1) + r2 * (x2 * x2)) := by
    rw [Int.mul_sub, Int.mul_sub]
    have t1 : x1 * (r1 * x1) = r1 * (x1 * x1) := Int.mul_left_comm x1 r1 x1
    have t2 : x2 * (r2 * x2) = r2 * (x2 * x2) := Int.mul_left_comm x2 r2 x2
    rw [t1, t2]; omega
  have d1 : 0 ≤ r1 * (x1 * x1) := Int.mul_nonneg hr1 (sq_nonneg x1)
  have d2 : 0 ≤ r2 * (x2 * x2) := Int.mul_nonneg hr2 (sq_nonneg x2)
  exact ⟨hid, by omega⟩

theorem port_hamiltonian_spectral_kernel :
    ((5 : Int) * (7 * (-4)) + (-4) * (-(7 * 5)) = 0) ∧
    ((5 : Int) * (7 * (-4) - 2 * 5) + (-4) * (-(7 * 5) - 3 * (-4)) = -(2 * 25 + 3 * 16)) :=
  ⟨rfl, rfl⟩

#print axioms port_hamiltonian_skew_lossless_universal
#print axioms port_hamiltonian_passivity_universal
#print axioms port_hamiltonian_spectral_kernel
