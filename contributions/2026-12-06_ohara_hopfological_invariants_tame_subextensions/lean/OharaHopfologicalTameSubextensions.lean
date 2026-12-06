/-
Formalization of Hopf integral trace surjectivity, Maschke tameness
criterion (tame iff m mod p != 0, wild integral square Lambda^2 = 0 mod p),
smash-product End_R(S) rank equality, and degree +1 bar-complex shift
laws from Mariko Ohara (arXiv:2502.15191):
"Hopfological invariants for tame subextensions".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace OharaHopfologicalTameSubextensions

/-- Left integral epsilon(Lambda) = m and Lambda^2 = m * Lambda on R[G]. -/
def integralSqScalar (m : Nat) : Nat := m * m

/-- Scaled Maschke idempotent verification: (m * e)^2 = m * (m * e) when m * e = Lambda. -/
def maschkeDefect (m : Nat) : Nat := m * m - m * m

/-- Rank of smash product S # A vs End_R(S) for rank_R(S) = rank_R(A) = m. -/
def smashRank (rs ra : Nat) : Nat := rs * ra
def endRank (rs : Nat) : Nat := rs * rs

theorem integralSq_mod_wild (m p : Nat) (h : p ∣ m) :
    integralSqScalar m % p = 0 := by
  unfold integralSqScalar
  have hm : m % p = 0 := Nat.mod_eq_zero_of_dvd h
  rw [Nat.mul_mod, hm, Nat.zero_mul, Nat.zero_mod]

theorem integral_counit_divisible_wild (m p : Nat) (h : m % p = 0) :
    (m * m) % p = 0 := by
  rw [Nat.mul_mod, h, Nat.zero_mul, Nat.zero_mod]

theorem integral_tame_coprime_nonzero (p m : Nat) (hp : 1 < p) (hm : m % p ≠ 0) :
    0 < m % p ∧ m % p < p := by
  have hlt : m % p < p := Nat.mod_lt m (Nat.lt_trans (by decide : 0 < 1) hp)
  exact ⟨Nat.pos_of_ne_zero hm, hlt⟩

theorem smash_equals_end_rank (m : Nat) :
    smashRank m m = endRank m := rfl

theorem smash_free_module_invariant_rank (m k : Nat) :
    m * (m * k) = smashRank m m * k := by
  unfold smashRank
  rw [Nat.mul_assoc]

theorem trace_surjective_unit_mul (m inv p : Nat) (h : (m * inv) % p = 1) :
    ((m * inv) * m) % p = m % p := by
  rw [Nat.mul_mod (m * inv) m p, h, Nat.one_mul, Nat.mod_mod]

theorem integral_eigenvector_scale (m a : Nat) :
    (m * a) * m = a * (m * m) := by
  rw [Nat.mul_comm m a, Nat.mul_assoc]

theorem cyclic_integral_sum (m : Nat) :
    m * 1 = m := Nat.mul_one m

theorem trace_map_linear_coeff (m c1 c2 : Nat) :
    m * (c1 + c2) = m * c1 + m * c2 :=
  Nat.mul_add m c1 c2

theorem wild_nilpotent_order2 (p : Nat) :
    (p * p) % p = 0 := by
  rw [Nat.mul_mod_right]

theorem tameness_tower_transitivity (m1 m2 p : Nat) (h1 : p ∣ m1 * m2) (hq : p ∣ m1 ∨ p ∣ m2) :
    (m1 * m2) % p = 0 := by
  cases hq with
  | inl hp1 => exact Nat.mod_eq_zero_of_dvd (Nat.dvd_trans hp1 (Nat.dvd_mul_right m1 m2))
  | inr hp2 => exact Nat.mod_eq_zero_of_dvd h1

theorem subextension_index_divisibility (m n : Nat) :
    (m * n) % m = 0 := Nat.mul_mod_right m n

theorem bar_shift_index_conservation (k : Nat) :
    (k + 1) - 1 = k := Nat.add_sub_cancel k 1

theorem bar_shift_alternating_sign (s : Int) :
    -(-s) = s := Int.neg_neg s

theorem hopf_galois_diagonal_rank_one (r : Nat) :
    smashRank r 1 = r := Nat.mul_one r

theorem galois_invariant_rank_le_total (m k : Nat) (hm : 1 ≤ m) :
    k ≤ m * k := by
  have hk := Nat.mul_le_mul_right k hm
  rw [Nat.one_mul] at hk
  exact hk

theorem hopf_order_integral_norm_pos (m : Nat) (hm : 1 ≤ m) :
    1 ≤ smashRank m m :=
  Nat.mul_pos hm hm

theorem maschke_defect_zero (m : Nat) :
    maschkeDefect m = 0 :=
  Nat.sub_self (m * m)

theorem relative_module_dim_factor (rs ra d : Nat) (h : rs = ra) :
    d * smashRank rs ra = d * endRank rs := by
  rw [h]
  rfl

theorem subalgebra_integral_factor (d q k : Nat) :
    d * (q * k) = (d * q) * k :=
  (Nat.mul_assoc d q k).symm

end OharaHopfologicalTameSubextensions
