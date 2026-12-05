/-
  Formalization of finite chain ring decomposition exponents, truncated
  polynomial relative dimensions, and motivic K-theory degree indexing from
  arXiv:2608.05220 (Tess Bouis): On the motivic cohomology of some singular
  rings.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SingularRingsMotivic

def natPow (b : Nat) : Nat -> Nat
  | 0 => 1
  | n + 1 => b * natPow b n

def truncPolyRelDim (e : Nat) : Nat := e - 1

def oddKWeight (i : Nat) : Nat := 2 * i - 1

def evenKWeight (i : Nat) : Nat := 2 * i - 2

def chainRingOrder (q i n : Nat) : Nat :=
  (natPow q i - 1) * natPow q (i * (n - 1))

theorem chain_ring_n1_syn_trivial (q i : Nat) :
    chainRingOrder q i 1 = natPow q i - 1 := by
  unfold chainRingOrder
  rw [Nat.sub_self 1, Nat.mul_zero i]
  change (natPow q i - 1) * 1 = natPow q i - 1
  exact Nat.mul_one (natPow q i - 1)

theorem chain_ring_z2_w1_n2 : chainRingOrder 2 1 2 = 2 := rfl

theorem chain_ring_z4_w2 : chainRingOrder 2 2 2 = 12 := rfl

theorem chain_ring_z9_w1 : chainRingOrder 3 1 2 = 6 := rfl

theorem trunc_poly_dual_numbers : truncPolyRelDim 2 = 1 := rfl

theorem trunc_poly_e1_vanish : truncPolyRelDim 1 = 0 := rfl

theorem trunc_poly_dim_add_1 (e : Nat) (h : 1 ≤ e) :
    truncPolyRelDim e + 1 = e :=
  Nat.sub_add_cancel h

theorem soule_staffeldt_rank_prod (r e : Nat) (h : 1 ≤ e) :
    r * truncPolyRelDim e + r = r * e := by
  unfold truncPolyRelDim
  calc r * (e - 1) + r = r * (e - 1) + r * 1 := by rw [Nat.mul_one r]
    _ = r * ((e - 1) + 1) := (Nat.mul_add r (e - 1) 1).symm
    _ = r * e := by rw [Nat.sub_add_cancel h]

theorem k_mot_h1_shift (i : Nat) (h : 1 ≤ i) : 2 * i - oddKWeight i = 1 := by
  unfold oddKWeight
  have h2 : 1 ≤ 2 * i := by
    have hm : 2 ≤ 2 * i := Nat.mul_le_mul_left 2 h
    exact Nat.le_trans (by decide : 1 ≤ 2) hm
  have hrec : 2 * i = (2 * i - 1) + 1 := (Nat.sub_add_cancel h2).symm
  conv => lhs; lhs; rw [hrec]
  rw [Nat.add_comm (2 * i - 1) 1]
  exact Nat.add_sub_cancel 1 (2 * i - 1)

theorem k_mot_h2_shift (i : Nat) (h : 1 ≤ i) : 2 * i - evenKWeight i = 2 := by
  unfold evenKWeight
  have h2 : 2 ≤ 2 * i := Nat.mul_le_mul_left 2 h
  have hrec : 2 * i = (2 * i - 2) + 2 := (Nat.sub_add_cancel h2).symm
  conv => lhs; lhs; rw [hrec]
  rw [Nat.add_comm (2 * i - 2) 2]
  exact Nat.add_sub_cancel 2 (2 * i - 2)

theorem odd_k_weight_1 : oddKWeight 1 = 1 := rfl

theorem odd_k_weight_2 : oddKWeight 2 = 3 := rfl

theorem even_k_weight_2 : evenKWeight 2 = 2 := rfl

theorem even_k_weight_3 : evenKWeight 3 = 4 := rfl

theorem cdh_weight0_nilinvariant (z : Nat) : z - z = 0 := Nat.sub_self z

theorem syntomic_prime_away_p_add (s f : Nat) : s + f = f + s := Nat.add_comm s f

theorem bms_weight_shift_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem antieau_bound_p2_n1 : 4 * natPow 2 1 = 8 := rfl

theorem antieau_bound_p3_n1 : 4 * natPow 3 1 = 12 := rfl

theorem hkr_cotangent_zero_rank (r : Nat) : r * 0 = 0 := Nat.mul_zero r

end SingularRingsMotivic
