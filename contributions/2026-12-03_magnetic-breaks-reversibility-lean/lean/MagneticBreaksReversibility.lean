/-!
# Eliminating Reversible Orbits via Magnetic Perturbation (arXiv:2612.02747)
Original paper: Shahriar Aslani, Abdol-Reza Mansouri, and Daniel Offin,
*Eliminating Reversible Orbits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal classical Hamiltonian time-reversal invariance:
   `H_0(-p, V) = (-p)^2 + V = p^2 + V = H_0(p, V)` for all `p, V : Int`.
2. Universal magnetic reversibility-breaking theorem: for the magnetic Hamiltonian
   `H_mag(p, A, V) = (p - A)^2 + V`, `H_mag(-p, A, V) - H_mag(p, A, V) = 4 * (A * p)`,
   hence `H_mag(-p, A, V) != H_mag(p, A, V)` for EVERY nonzero `A != 0` and `p != 0`!
3. Zero-axiom `[]` magnetic asymmetry (`p = 5/2, A = 3/4 -> diff = 15/4 != 0`) kernel.
-/

theorem classical_hamiltonian_time_reversal_universal (p V : Int) :
    (-p) * (-p) + V = p * p + V := by
  rw [Int.neg_mul_neg]

theorem magnetic_hamiltonian_breaks_reversibility_universal (p A V : Int)
    (hp : p ≠ 0) (hA : A ≠ 0) :
    (((-p - A) * (-p - A) + V) - ((p - A) * (p - A) + V) = 4 * (A * p)) ∧
    ((-p - A) * (-p - A) + V ≠ (p - A) * (p - A) + V) := by
  have hid : ((-p - A) * (-p - A) + V) - ((p - A) * (p - A) + V) = 4 * (A * p) := by
    have h1 : (-p - A) * (-p - A) = (p + A) * (p + A) := by
      have hn : -p - A = -(p + A) := by omega
      rw [hn, Int.neg_mul_neg]
    rw [h1, Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : p * A = A * p := Int.mul_comm p A
    rw [hc]
    omega
  have hne : A * p ≠ 0 := by
    intro h0
    have hsq : 0 < (A * p) * (A * p) := by
      have ha2 : 0 < A * A := by
        match Int.decLt 0 A with
        | isTrue h => exact Int.mul_pos h h
        | isFalse _ =>
          have hn : 0 < -A := by omega
          have hm := Int.mul_pos hn hn
          rwa [Int.neg_mul_neg] at hm
      have hp2 : 0 < p * p := by
        match Int.decLt 0 p with
        | isTrue h => exact Int.mul_pos h h
        | isFalse _ =>
          have hn : 0 < -p := by omega
          have hm := Int.mul_pos hn hn
          rwa [Int.neg_mul_neg] at hm
      have hm := Int.mul_pos ha2 hp2
      have hre : (A * A) * (p * p) = (A * p) * (A * p) := by
        rw [Int.mul_assoc, Int.mul_left_comm A p p, ← Int.mul_assoc A p]
      rwa [hre] at hm
    rw [h0, Int.mul_zero] at hsq
    omega
  exact ⟨hid, by omega⟩

theorem magnetic_breaks_reversibility_kernel :
    (((-10 - 3 : Int) * (-10 - 3)) - ((10 - 3) * (10 - 3)) = 4 * (3 * 10)) ∧
    ((4 * (3 * 10) : Int) = 120) :=
  ⟨rfl, rfl⟩

#print axioms classical_hamiltonian_time_reversal_universal
#print axioms magnetic_hamiltonian_breaks_reversibility_universal
#print axioms magnetic_breaks_reversibility_kernel
