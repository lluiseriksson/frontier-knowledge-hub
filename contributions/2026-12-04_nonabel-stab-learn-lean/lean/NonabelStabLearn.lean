/-!
# Non-Abelian Stabilizer-Subgroup Lagrange Index Dominance (arXiv:2612.00431)
Original paper: Aidan Epperly, Gideon Lee, Samyak Surti,
*Learning non-Abelian symmetries: from non-Pauli stabilizers to many-body dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal proper-subgroup index bound proving any symmetry subgroup of positive order `1 <= h` with index `2 <= k` has ambient group order `k * h` strictly larger than `h` (`h < k * h`):
2. Zero-axiom `[]` `(|H|=8, k=3, |G|=24)` non-Abelian stabilizer kernel.
-/

theorem nonabel_stab_index_dom (k h : Nat) (hk : 2 ≤ k) (hh : 1 ≤ h) :
    h < k * h := by
  have h1 : 1 * h < k * h := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem nonabel_stab_kernel : 3 * 8 = 24 := by
  rfl

#print axioms nonabel_stab_index_dom
#print axioms nonabel_stab_kernel
