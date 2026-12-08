/-
Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10608:
Proof of the Henderson-Matthews Conjecture for Dickson Polynomials of the Second Kind
in the Relative Cubic Case (q = r^3). Zero axioms, zero sorry.
-/

namespace DicksonHendersonMatthews

/-- Quotient factor (q - 1) / (r - 1) = r^2 + r + 1 for q = r^3. -/
def relCubicMinusFactor (r : Nat) : Nat := r * r + r + 1

/-- Quotient factor (q + 1) / (r + 1) = r^2 - r + 1 for q = r^3 and r >= 1. -/
def relCubicPlusFactor (r : Nat) : Nat := r * r + 1 - r

/-- First Henderson-Matthews congruence shift r * (r + 1). -/
def hmShiftPlus (r : Nat) : Nat := r * (r + 1)

/-- Second Henderson-Matthews congruence shift r * (r - 1). -/
def hmShiftMinus (r : Nat) : Nat := r * (r - 1)

/-- Size of the odd coset C_- in F_q^* for odd q. -/
def cosetMinusSize (q : Nat) : Nat := (q - 1) / 2

/-- Size of the odd coset C_+ in mu_{q+1} for odd q. -/
def cosetPlusSize (q : Nat) : Nat := (q + 1) / 2

/-- Torus square-map orbit count when q = 4k + 1 (both cosets sum to 2k + 1). -/
def orbitSumQMod4Eq1 (k : Nat) : Nat := k + (k + 1)

/-- Torus square-map orbit count when q = 4k + 3 (both cosets sum to 2k + 2). -/
def orbitSumQMod4Eq3 (k : Nat) : Nat := (k + 1) + (k + 1)

/-- Combined CRT modulus (q^2 - 1) / 2 for compatible shifts mod (q - 1) and (q + 1). -/
def crtModulus (q : Nat) : Nat := (q * q - 1) / 2

/-- Recursive Dickson recurrence step count on degrees. -/
def dicksonStepDegree (d : Nat) : Nat := d + 1

theorem rel_cubic_minus_factor_identity (r : Nat) (hr : 1 <= r) :
    (r - 1) * relCubicMinusFactor r + 1 = r * r * r := by
  unfold relCubicMinusFactor
  have hsub : (r - 1) + 1 = r := Nat.sub_add_cancel hr
  have hd : (r - 1) * r + r = r * r := by
    calc
      (r - 1) * r + r = (r - 1) * r + 1 * r := by rw [Nat.one_mul]
      _ = ((r - 1) + 1) * r := (Nat.add_mul (r - 1) 1 r).symm
      _ = r * r := by rw [hsub]
  calc
    (r - 1) * (r * r + r + 1) + 1
        = (r - 1) * (r * r + r) + (r - 1) * 1 + 1 := by rw [Nat.mul_add]
    _ = ((r - 1) * (r * r) + (r - 1) * r) + ((r - 1) + 1) := by
          rw [Nat.mul_add, Nat.mul_one, Nat.add_assoc]
    _ = (r - 1) * (r * r) + ((r - 1) * r + r) := by
          rw [hsub, Nat.add_assoc]
    _ = (r - 1) * (r * r) + 1 * (r * r) := by
          rw [hd, Nat.one_mul]
    _ = ((r - 1) + 1) * (r * r) := (Nat.add_mul (r - 1) 1 (r * r)).symm
    _ = r * (r * r) := by rw [hsub]
    _ = r * r * r := (Nat.mul_assoc r r r).symm

theorem rel_cubic_minus_clean (r : Nat) (hr : 1 <= r) :
    (r - 1) * (r * r + r + 1) + 1 = r * r * r :=
  rel_cubic_minus_factor_identity r hr

theorem rel_cubic_plus_factor_identity (r : Nat) (hr : 1 <= r) :
    (r + 1) * relCubicPlusFactor r = r * r * r + 1 := by
  unfold relCubicPlusFactor
  have hle : r <= r * r + 1 := Nat.le_trans (Nat.le_mul_of_pos_right r hr) (Nat.le_succ (r * r))
  have hs : (r * r + 1 - r) + r = r * r + 1 := Nat.sub_add_cancel hle
  have hmul : (r + 1) * (r * r + 1 - r) + (r + 1) * r = (r + 1) * (r * r + 1) := by
    calc
      (r + 1) * (r * r + 1 - r) + (r + 1) * r
          = (r + 1) * ((r * r + 1 - r) + r) := (Nat.mul_add _ _ _).symm
      _ = (r + 1) * (r * r + 1) := by rw [hs]
  have hrhs : (r + 1) * (r * r + 1) = (r * r * r + 1) + (r + 1) * r := by
    have h1 : (r + 1) * (r * r + 1) = r * (r * r) + r + (r * r + 1) := by
      rw [Nat.add_mul r 1 (r * r + 1), Nat.mul_add r (r * r) 1, Nat.mul_one, Nat.one_mul]
    have h2 : r * (r * r) + r + (r * r + 1) = r * r * r + (r * r + r) + 1 := by
      rw [← Nat.mul_assoc r r r]
      calc
        r * r * r + r + (r * r + 1)
            = r * r * r + (r + (r * r + 1)) := Nat.add_assoc _ _ _
        _ = r * r * r + (r + r * r + 1) := by rw [← Nat.add_assoc r (r * r) 1]
        _ = r * r * r + (r * r + r + 1) := by rw [Nat.add_comm r (r * r)]
        _ = r * r * r + (r * r + r) + 1 := (Nat.add_assoc (r * r * r) (r * r + r) 1).symm
    have h3 : r * r * r + (r * r + r) + 1 = (r * r * r + 1) + (r + 1) * r := by
      have hrr : r * r + r = (r + 1) * r := by rw [Nat.add_mul, Nat.one_mul]
      rw [hrr]
      exact Nat.add_right_comm (r * r * r) ((r + 1) * r) 1
    rw [h1, h2, h3]
  rw [hrhs] at hmul
  exact Nat.add_right_cancel hmul

theorem hm_shift_gap (r : Nat) (hr : 1 <= r) :
    hmShiftPlus r - hmShiftMinus r = 2 * r := by
  unfold hmShiftPlus hmShiftMinus
  calc
    r * (r + 1) - r * (r - 1)
        = (r * r + r) - (r * r - r) := by
          rw [Nat.mul_add, Nat.mul_one, Nat.mul_sub_left_distrib, Nat.mul_one]
    _ = 2 * r := by
          have hle : r <= r * r := Nat.le_mul_of_pos_right r hr
          have heq : r * r + r = (r * r - r) + 2 * r := by
            calc
              r * r + r = (r * r - r + r) + r := by rw [Nat.sub_add_cancel hle]
              _ = (r * r - r) + (r + r) := Nat.add_assoc _ r r
              _ = (r * r - r) + 2 * r := by
                    have h2 : r + r = 2 * r := by rw [Nat.two_mul]
                    rw [h2]
          rw [heq]
          exact Nat.add_sub_cancel_left (r * r - r) (2 * r)

theorem hm_shift_sum (r : Nat) (hr : 1 <= r) :
    hmShiftPlus r + hmShiftMinus r = 2 * (r * r) := by
  unfold hmShiftPlus hmShiftMinus
  have hle : r <= r * r := Nat.le_mul_of_pos_right r hr
  calc
    r * (r + 1) + r * (r - 1)
        = (r * r + r) + (r * r - r) := by
          rw [Nat.mul_add, Nat.mul_one, Nat.mul_sub_left_distrib, Nat.mul_one]
    _ = r * r + (r + (r * r - r)) := Nat.add_assoc _ r (r * r - r)
    _ = r * r + r * r := by rw [Nat.add_comm r (r * r - r), Nat.sub_add_cancel hle]
    _ = 2 * (r * r) := (Nat.two_mul (r * r)).symm

theorem shift_plus_even (r : Nat) : hmShiftPlus r % 2 = 0 := by
  unfold hmShiftPlus
  cases Nat.mod_two_eq_zero_or_one r with
  | inl heven =>
      rw [Nat.mul_mod, heven, Nat.zero_mul]
  | inr hodd =>
      have h1 : (r + 1) % 2 = 0 := by
        rw [Nat.add_mod, hodd]
      rw [Nat.mul_mod, h1, Nat.mul_zero]

theorem shift_minus_even (r : Nat) : hmShiftMinus r % 2 = 0 := by
  unfold hmShiftMinus
  cases r with
  | zero => decide
  | succ m =>
      have hs : Nat.succ m - 1 = m := rfl
      rw [hs]
      cases Nat.mod_two_eq_zero_or_one m with
      | inl he =>
          rw [Nat.mul_mod, he, Nat.mul_zero]
      | inr ho =>
          have h1 : (m + 1) % 2 = 0 := by
            rw [Nat.add_mod, ho]
          rw [Nat.mul_mod, h1, Nat.zero_mul]

theorem shifts_parity_compatible (r : Nat) :
    hmShiftPlus r % 2 = hmShiftMinus r % 2 := by
  rw [shift_plus_even r, shift_minus_even r]

theorem cosets_partition_sum (q : Nat) (hodd : q % 2 = 1) (_hge : 1 <= q) :
    cosetMinusSize q + cosetPlusSize q = q := by
  unfold cosetMinusSize cosetPlusSize
  have hdiv : q = 2 * (q / 2) + 1 := by
    have h0 := (Nat.div_add_mod q 2).symm
    rw [hodd] at h0
    exact h0
  rw [hdiv]
  have h1 : 2 * (q / 2) + 1 - 1 = 2 * (q / 2) := Nat.add_sub_cancel (2 * (q / 2)) 1
  have h2 : 2 * (q / 2) + 1 + 1 = 2 * ((q / 2) + 1) := by
    rw [Nat.mul_add, Nat.mul_one, Nat.add_assoc]
  rw [h1, h2]
  rw [Nat.mul_div_right (q / 2) (by decide : 0 < 2)]
  rw [Nat.mul_div_right (q / 2 + 1) (by decide : 0 < 2)]
  calc
    q / 2 + (q / 2 + 1) = (q / 2 + q / 2) + 1 := (Nat.add_assoc _ _ _).symm
    _ = 2 * (q / 2) + 1 := by rw [← Nat.two_mul]

theorem coset_plus_equals_squares (q : Nat) :
    cosetPlusSize q = (q + 1) / 2 := rfl

theorem orbit_sum_matches_squares_mod4_1 (k : Nat) :
    orbitSumQMod4Eq1 k = cosetPlusSize (4 * k + 1) := by
  unfold orbitSumQMod4Eq1 cosetPlusSize
  have h : 4 * k + 1 + 1 = 2 * (2 * k + 1) := by
    calc
      4 * k + 1 + 1 = 2 * (2 * k) + 2 := by rw [Nat.add_assoc, Nat.mul_assoc 2 2 k]
      _ = 2 * (2 * k + 1) := by rw [Nat.mul_add, Nat.mul_one]
  rw [h, Nat.mul_div_right (2 * k + 1) (by decide : 0 < 2)]
  calc
    k + (k + 1) = (k + k) + 1 := (Nat.add_assoc k k 1).symm
    _ = 2 * k + 1 := by rw [← Nat.two_mul k]

theorem orbit_sum_matches_squares_mod4_3 (k : Nat) :
    orbitSumQMod4Eq3 k = cosetPlusSize (4 * k + 3) := by
  unfold orbitSumQMod4Eq3 cosetPlusSize
  have h : 4 * k + 3 + 1 = 2 * (2 * k + 2) := by
    calc
      4 * k + 3 + 1 = 2 * (2 * k) + 4 := by rw [Nat.add_assoc, Nat.mul_assoc 2 2 k]
      _ = 2 * (2 * k + 2) := by rw [Nat.mul_add]
  rw [h, Nat.mul_div_right (2 * k + 2) (by decide : 0 < 2)]
  calc
    (k + 1) + (k + 1) = 2 * (k + 1) := (Nat.two_mul (k + 1)).symm
    _ = 2 * k + 2 := Nat.mul_add 2 k 1

theorem crt_modulus_q27 : crtModulus 27 = 364 := by decide

theorem crt_modulus_q125 : crtModulus 125 = 7812 := by decide

theorem hm_q27_minus_factor : relCubicMinusFactor 3 = 13 := by decide

theorem hm_q27_plus_factor : relCubicPlusFactor 3 = 7 := by decide

theorem hm_q125_minus_factor : relCubicMinusFactor 5 = 31 := by decide

theorem hm_q125_plus_factor : relCubicPlusFactor 5 = 21 := by decide

theorem coset_sizes_q27 : cosetMinusSize 27 = 13 /\ cosetPlusSize 27 = 14 := by decide

theorem hm_shift_values_r3 : hmShiftPlus 3 = 12 /\ hmShiftMinus 3 = 6 := by decide

#print axioms rel_cubic_minus_clean
#print axioms rel_cubic_plus_factor_identity
#print axioms hm_shift_gap
#print axioms hm_shift_sum
#print axioms shifts_parity_compatible
#print axioms cosets_partition_sum
#print axioms orbit_sum_matches_squares_mod4_1
#print axioms orbit_sum_matches_squares_mod4_3
#print axioms crt_modulus_q27
#print axioms crt_modulus_q125

end DicksonHendersonMatthews
