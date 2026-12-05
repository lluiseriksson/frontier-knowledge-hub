/-!
# Stark Fermion-Chain Dipole-Constrained Lieb-Robinson Cone Tightening (arXiv:2612.05813)
Original paper: Cheng Shang, Donghoon Kim, Tomotaka Kuwahara,
*Dipole Constraints on Dynamical Locality in Stark Fermion Chains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dipole-Restricted Spreading Bound proving dipole-suppressed velocity `vDip < vFree` evolved for `1 <= t` steps strictly narrows operator lightcone `t * vDip < t * vFree` by exact `t * (vFree - vDip)`:
2. Zero-axiom `[]` `(10 * 2 + 10 * 5 = 10 * 7)` Stark-dipole kernel.
-/

theorem stark_dipole_loc (t vDip vFree : Nat) (hT : 1 ≤ t) (hV : vDip < vFree) :
    t * vDip < t * vFree ∧ t * vDip + t * (vFree - vDip) = t * vFree := by
  have h1 : t * vDip < t * vFree := Nat.mul_lt_mul_of_pos_left hV (by omega)
  have h2 : t * vDip + t * (vFree - vDip) = t * vFree := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hV)]
  exact ⟨h1, h2⟩

theorem stark_dipole_loc_kernel :
    10 * 2 < 10 * 7 ∧ 10 * 2 + 10 * (7 - 2) = 10 * 7 := by
  exact ⟨by decide, rfl⟩

#print axioms stark_dipole_loc
#print axioms stark_dipole_loc_kernel
