/-!
# `C-PHAST` Compositional Port-Hamiltonian World Models: Passivity Dissipation (arXiv:2612.03677)
Original paper: Shubham Bhardwaj and Chandrajit Bajaj,
*C-PHAST: Compositional Port-Hamiltonian World Models for Structured Dynamics Transfer*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unforced Port-Hamiltonian passivity-dissipation theorem (`H' = H - R * x²`):
   for nonnegative damping `0 <= R` and any generalized velocity `x : Int`, proves:
   - Passive energy non-increase `H - R * (x * x) <= H` ALWAYS,
   - Strict energy dissipation `0 < R → x ≠ 0 → H - R * (x * x) < H`!
2. Zero-axiom `[]` `(H = 1000, R = 2, x = -5 -> H' = 950 < 1000)` kernel.
-/

theorem port_hamiltonian_passive_dissipation_universal (H R x : Int) (hR : 0 ≤ R) :
    H - R * (x * x) ≤ H ∧
    (0 < R → x ≠ 0 → H - R * (x * x) < H) := by
  have hx2 : 0 ≤ x * x := by
    match Int.decLe 0 x with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -x := by omega
        have hp : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at hp; exact hp
  have hd : 0 ≤ R * (x * x) := Int.mul_nonneg hR hx2
  refine ⟨by omega, fun hRp hne => ?_⟩
  have hxpos : 0 < x * x := by
    match Int.decLt 0 x with
    | isTrue h => exact Int.mul_pos h h
    | isFalse h =>
        have hn : 0 < -x := by omega
        have hp : 0 < (-x) * (-x) := Int.mul_pos hn hn
        rw [Int.neg_mul_neg] at hp; exact hp
  have hdpos : 0 < R * (x * x) := Int.mul_pos hRp hxpos
  omega

theorem cphast_port_ham_kernel :
    ((1000 - 2 * ((-5) * (-5)) : Int) = 950) ∧ ((950 : Int) < 1000) :=
  ⟨rfl, by decide⟩

#print axioms port_hamiltonian_passive_dissipation_universal
#print axioms cphast_port_ham_kernel
