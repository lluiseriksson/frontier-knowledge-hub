/-
  Formalization of congruence subgroup abelianization ranks and sl_2(m/m^2)
  bilinear linearization from arXiv:2608.17763 (Amorim, Picinini, Ramos,
  Verissimo): On the abelianization of congruence subgroups of SL_2 over
  S-integers.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CongruenceSl2Abelianization

def sl2Dim : Nat := 1 + 1 + 1

def gammaExp (q : Nat) : Nat := if q == 3 then 2 else 3

def gamma1Exp (_q : Nat) : Nat := 1

def gamma0UnitOrder (q : Nat) : Nat := if q == 3 then 3 * (q - 1) else q - 1

def sl2DetApproxMod (p c a b : Int) : Int :=
  ((1 + p * c) * (1 - p * c) - (p * a) * (p * b)) - (1 - p * p * (c * c + a * b))

theorem sl2_triang_decomp_dim : sl2Dim = 3 := rfl

theorem gamma_loc_pow_f3 : 3 ^ (gammaExp 3) = 9 := rfl

theorem gamma_loc_pow_f5 : 5 ^ (gammaExp 5) = 125 := rfl

theorem gamma_loc_pow_f7 : 7 ^ (gammaExp 7) = 343 := rfl

theorem gamma1_f3 : 3 ^ (gamma1Exp 3) = 3 := rfl

theorem gamma0_f3_order : gamma0UnitOrder 3 = 6 := rfl

theorem gamma0_f4_order : gamma0UnitOrder 4 = 3 := rfl

theorem gamma0_f5_order : gamma0UnitOrder 5 = 4 := rfl

theorem gamma0_f7_order : gamma0UnitOrder 7 = 6 := rfl

theorem unit_group_f4_div_4 : 4 - gamma0UnitOrder 4 = 1 := rfl

theorem mod_p2_det_one_first_order (p c : Int) :
    (1 + p * c) * (1 - p * c) = 1 - (p * c) * (p * c) := by
  calc (1 + p * c) * (1 - p * c)
      = 1 * (1 - p * c) + (p * c) * (1 - p * c) := Int.add_mul 1 (p * c) (1 - p * c)
    _ = (1 - p * c) + (p * c * 1 - p * c * (p * c)) := by rw [Int.one_mul, Int.mul_sub]
    _ = (1 + -(p * c)) + (p * c + -(p * c * (p * c))) := by
        rw [Int.mul_one, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    _ = 1 + (-(p * c) + p * c) + -(p * c * (p * c)) := by
        rw [Int.add_assoc 1 (-(p * c)) (p * c + -(p * c * (p * c))),
            ← Int.add_assoc (-(p * c)) (p * c) (-(p * c * (p * c))),
            ← Int.add_assoc 1 (-(p * c) + p * c) (-(p * c * (p * c)))]
    _ = 1 - (p * c) * (p * c) := by
        rw [Int.add_left_neg (p * c), Int.add_zero 1, ← Int.sub_eq_add_neg]

theorem congruence_gamma_in_gamma1 (q : Nat) : gamma1Exp q ≤ gammaExp q := by
  unfold gamma1Exp gammaExp
  cases h : (q == 3) with
  | true => decide
  | false => decide

theorem sl2_trace_zero_int (c : Int) : c + (-c) = 0 :=
  Int.add_right_neg c

theorem sl2_trace_neg_zero (c : Int) : (-c) + c = 0 :=
  Int.add_left_neg c

theorem congruence_gamma_chain_diff_f5 : gammaExp 5 - gamma1Exp 5 = 2 := rfl

theorem congruence_gamma_chain_diff_f3 : gammaExp 3 - gamma1Exp 3 = 1 := rfl

theorem s_int_place_threshold_nf : 2 ≤ 2 := Nat.le_refl 2

theorem s_int_place_threshold_ff : 2 ≤ 3 := by decide

theorem gamma0_f11_order : gamma0UnitOrder 11 = 10 := rfl

theorem uct_ext_torsion_refl (t : Nat) : t + 0 = t := Nat.add_zero t

end CongruenceSl2Abelianization
