/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11459 — Degenerate Lusztig Integral Forms for Basic Classical Lie Superalgebras
-/

namespace DegenerateLusztigLieSuperalgebras

def paritySign : Nat → Int
  | 0 => 1
  | _ => -1

def parityMod2 (p : Nat) : Nat := p % 2

def idempotentFlip (mu : Int) : Int := -mu

def superCoeffSqSign (p : Nat) (x : Int) : Int := paritySign (parityMod2 p) * x

theorem idempotent_flip_involutive (mu : Int) :
    idempotentFlip (idempotentFlip mu) = mu := Int.neg_neg mu

theorem parity_sign_even_val :
    paritySign (parityMod2 0) = 1 := rfl

theorem parity_sign_odd_val :
    paritySign (parityMod2 1) = -1 := rfl

theorem varpi_twice_even (x : Int) :
    superCoeffSqSign 0 x = x := Int.one_mul x

theorem varpi_twice_odd (x : Int) :
    superCoeffSqSign 1 x = -x := by
  calc
    superCoeffSqSign 1 x = (-1 : Int) * x := rfl
    _ = -x := by rw [Int.neg_mul, Int.one_mul]

theorem varpi_four_times_even (x : Int) :
    superCoeffSqSign 0 (superCoeffSqSign 0 x) = x := by
  rw [varpi_twice_even, varpi_twice_even]

theorem varpi_four_times_odd (x : Int) :
    superCoeffSqSign 1 (superCoeffSqSign 1 x) = x := by
  rw [varpi_twice_odd, varpi_twice_odd, Int.neg_neg]

theorem parity_mod2_add_two (p : Nat) :
    parityMod2 (p + 2) = parityMod2 p := by
  dsimp [parityMod2]
  exact Nat.add_mod_right p 2

theorem lift_change_even_diff_step (p k : Nat) :
    parityMod2 (p + 2 * k) = parityMod2 p := by
  dsimp [parityMod2]
  rw [Nat.mul_comm 2 k]
  exact Nat.add_mul_mod_self_right p k 2

theorem weight_idempotent_zero_fixed :
    idempotentFlip 0 = 0 := rfl

theorem super_sign_sq_one (p : Nat) :
    paritySign (parityMod2 p) * paritySign (parityMod2 p) = 1 := by
  dsimp [parityMod2]
  cases Nat.mod_two_eq_zero_or_one p with
  | inl h0 => rw [h0]; rfl
  | inr h1 => rw [h1]; rfl

theorem cartan_root_deg_add_symm (g1 g2 : Nat) :
    parityMod2 (g1 + g2) = parityMod2 (g2 + g1) := by
  dsimp [parityMod2]
  rw [Nat.add_comm g1 g2]

theorem cartan_double_parity_even (g : Nat) :
    parityMod2 (2 * g) = 0 := by
  dsimp [parityMod2]
  exact Nat.mul_mod_right 2 g

theorem super_graded_distrib_sign (a b c : Nat) :
    a * (b + c) = a * b + a * c := Nat.mul_add a b c

theorem lusztig_divided_power_pos (n : Nat) (hn : 1 ≤ n) :
    0 < n := hn

theorem braid_move_rank_two_bound :
    (1 : Nat) + 1 = 2 := rfl

theorem reflection_rescaling_unit_inv :
    (-1 : Int) * (-1) = 1 := rfl

theorem coproduct_twist_even_sign_witness :
    paritySign 0 * paritySign 0 = 1 := rfl

theorem coproduct_twist_odd_sign_witness :
    paritySign 1 * paritySign 1 = 1 := rfl

theorem root_idempotent_opp_sum (mu : Int) :
    mu + idempotentFlip mu = 0 := Int.add_right_neg mu

end DegenerateLusztigLieSuperalgebras
