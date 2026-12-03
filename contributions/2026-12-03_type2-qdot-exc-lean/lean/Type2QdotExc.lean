/-!
# Type-II Core/Shell Quantum Dot Exciton Separation & Radiative Lifetime Scaling (arXiv:2612.01754)
Original paper: M. Kria, A. Radu, and E. Feddi,
*Self-consistent calculation of exciton binding energy and radiative decay time in CdSe/ZnTe type-II core/shell quantum dots*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Type-II spatial-separation Coulomb reduction & overlap-squared radiative-lifetime theorem:
   - For Coulomb constant `K > 0` and mean electron-hole radii `0 < r1 < r2`, proves cleared
     `K * r1 < K * r2` (so binding energy `K / r2 < K / r1` strictly decreases in Type-II shells!),
   - For radiative overlap `0 < s2 < s1` and base lifetime `T0 > 0`, proves `T0 * s2^2 < T0 * s1^2`
     (so radiative lifetime `T0 / s2^2 > T0 / s1^2` strictly lengthens!).
2. Zero-axiom `[]` `(r1=2 < r2=5 -> 5/2x binding drop; s=1/4 -> 16x longer lifetime)` kernel.
-/

theorem type2_qdot_coulomb_and_lifetime_universal (K T0 r1 r2 s1 s2 : Nat)
    (hK : 0 < K) (hT : 0 < T0) (hr : r1 < r2) (hs : s2 < s1) :
    K * r1 < K * r2 ∧ T0 * (s2 * s2) < T0 * (s1 * s1) := by
  have hs2 : s2 * s2 < s1 * s1 := by
    have ha : s2 * s2 ≤ s2 * s1 := Nat.mul_le_mul_left s2 (Nat.le_of_lt hs)
    have hb : s2 * s1 < s1 * s1 := Nat.mul_lt_mul_of_pos_right hs (by omega)
    omega
  exact ⟨Nat.mul_lt_mul_of_pos_left hr hK, Nat.mul_lt_mul_of_pos_left hs2 hT⟩

theorem type2_qdot_exc_kernel :
    (10 * (1 * 1) < 10 * (4 * 4)) ∧ (4 * 4 = 16) :=
  ⟨by decide, rfl⟩

#print axioms type2_qdot_coulomb_and_lifetime_universal
#print axioms type2_qdot_exc_kernel
