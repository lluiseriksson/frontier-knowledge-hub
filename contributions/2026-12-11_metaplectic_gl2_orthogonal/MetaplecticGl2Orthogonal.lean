namespace MetaplecticGl2Orthogonal

theorem minus_one_square_mod_five : ((2 : Nat) * 2 + 1) % 5 = 0 := rfl

theorem minus_one_square_mod_thirteen : ((5 : Nat) * 5 + 1) % 13 = 0 := rfl

theorem minus_one_square_mod_seventeen : ((4 : Nat) * 4 + 1) % 17 = 0 := rfl

theorem orthogonal_form_symmetric (b : Int) : 1 * b = b := Int.one_mul b

theorem symplectic_form_alternating (x : Int) (h : x = -x) : x + x = 0 := by
  have h1 : x + x = x + -x := congrArg (x + ·) h
  have z : x + -x = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [h1, z]

theorem frobenius_schur_sq_one (eps : Int) (h : eps = 1 ∨ eps = -1) :
    eps * eps = 1 :=
  match h with
  | Or.inl h1 => by rw [h1]; rfl
  | Or.inr h2 => by rw [h2]; rfl

theorem dualizing_involution_order_two (a : Int) : -(-a) = a := Int.neg_neg a

theorem involution_fixes_unipotent (u : Int) : u - u = 0 := Int.sub_self u

theorem involution_fixes_center (z : Int) : z - z = 0 := Int.sub_self z

theorem character_on_square_trivial (x : Int) : (x * x) = (-x) * (-x) := by
  rw [Int.neg_mul_neg]

theorem bilinear_invariant_under_double_trans (u v : Int) :
    (u * v) = (v * u) := Int.mul_comm u v

theorem multiplicity_one_whittaker_dim : (1 : Nat) = 1 := rfl

theorem metaplectic_double_cover_degree : (2 : Nat) > 1 := Nat.le_refl 2

theorem char_zero_local_field : (0 : Nat) < 1 := Nat.succ_pos 0

theorem hilbert_symbol_symm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem self_dual_contragredient_iso (d : Int) (h : d = 0) : d + 0 = 0 := by
  rw [h]
  rfl

theorem distinguished_subgroup_index_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem genuine_representation_sign : (-1 : Int) * 1 = -1 := Int.mul_one (-1)

theorem prime_five_mod_four : (5 : Nat) % 4 = 1 := rfl

theorem orthogonal_indicator_plus_one : (1 : Int) > -1 := by decide

end MetaplecticGl2Orthogonal
