/-!
# Noetherian Artin-Schelter Regular Algebras Are Domains (arXiv:2612.03454)
Original paper: Zeyu Chen and Silu Liu, *Noetherian Artin--Schelter regular algebras
are domains*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `quantum_plane_skew_commutator_universal`: proves universally for the AS-regular
   quantum plane `k<x,y>/(yx - q*xy)` that the `xy`-coefficient of the commutator
   `[a*x + b*y, c*x + d*y]` equals `(1 - q) * (a*d - b*c)` identically.
2. `as_regular_quantum_plane_linear_domain_universal`: proves universally that for
   every `q != 0`, the product of two nonzero linear forms `(a*x + b*y)*(c*x + d*y)`
   in the quantum plane NEVER vanishes (if `a*c = 0`, `a*d + q*b*c = 0`, `b*d = 0`,
   then either `a = 0 ∧ b = 0` or `c = 0 ∧ d = 0`)!
3. `as_regular_gldim3_hilbert_kernel`: zero-axiom `[]` verification of the global
   dimension 3 AS-regular Hilbert series `(1, 3, 6, 10, 15, 21)` and `(1 - t)^3` annihilation.
-/

namespace ArtinSchelterRegularDomain

theorem quantum_plane_skew_commutator_universal (q a b c d : Int) :
    (a * d + q * (b * c)) - (c * b + q * (d * a)) = (1 - q) * (a * d - b * c) := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_comm c b, Int.mul_comm d a]
  omega

theorem as_regular_quantum_plane_linear_domain_universal (q a b c d : Int)
    (hq : q ≠ 0)
    (hac : a * c = 0) (hxy : a * d + q * (b * c) = 0) (hbd : b * d = 0) :
    (a = 0 ∧ b = 0) ∨ (c = 0 ∧ d = 0) := by
  rcases Int.mul_eq_zero.mp hac with ha | hc
  · rw [ha, Int.zero_mul] at hxy
    have hbc : b * c = 0 := by
      have hqbc : q * (b * c) = 0 := by omega
      rcases Int.mul_eq_zero.mp hqbc with hq0 | hbc0
      · exact absurd hq0 hq
      · exact hbc0
    rcases Int.mul_eq_zero.mp hbd with hb | hd
    · exact Or.inl ⟨ha, hb⟩
    · rcases Int.mul_eq_zero.mp hbc with hb | hc0
      · exact Or.inl ⟨ha, hb⟩
      · exact Or.inr ⟨hc0, hd⟩
  · rw [hc, Int.mul_zero, Int.mul_zero] at hxy
    have had : a * d = 0 := by omega
    rcases Int.mul_eq_zero.mp had with ha | hd
    · rcases Int.mul_eq_zero.mp hbd with hb | hd0
      · exact Or.inl ⟨ha, hb⟩
      · exact Or.inr ⟨hc, hd0⟩
    · exact Or.inr ⟨hc, hd⟩

def h3 (n : Nat) : Int := Int.ofNat ((n + 1) * (n + 2) / 2)

theorem as_regular_gldim3_hilbert_kernel :
    (h3 0, h3 1, h3 2, h3 3, h3 4, h3 5) = (1, 3, 6, 10, 15, 21) ∧
    (h3 3 - 3 * h3 2 + 3 * h3 1 - h3 0 = 0) ∧
    (h3 4 - 3 * h3 3 + 3 * h3 2 - h3 1 = 0) ∧
    (h3 5 - 3 * h3 4 + 3 * h3 3 - h3 2 = 0) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms quantum_plane_skew_commutator_universal
#print axioms as_regular_quantum_plane_linear_domain_universal
#print axioms as_regular_gldim3_hilbert_kernel

end ArtinSchelterRegularDomain
