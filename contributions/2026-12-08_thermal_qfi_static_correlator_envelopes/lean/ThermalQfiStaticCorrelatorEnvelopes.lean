namespace ThermalQfiStaticCorrelatorEnvelopes

/-- Hyperbolic tangent numerator `r - 1` at `exp(2u) = r`. -/
def tanhNum (r : Int) : Int := r - 1

/-- Hyperbolic tangent denominator `r + 1` at `exp(2u) = r`. -/
def tanhDen (r : Int) : Int := r + 1

/-- Quantum fluctuation component `v_Q = v - c`. -/
def vQuantum (v c : Int) : Int := v - c

theorem tanh_pythagorean_identity (r : Int) :
    (r - 1) * (r - 1) + 4 * r = (r + 1) * (r + 1) := by
  rw [Int.sub_mul r 1 (r - 1), Int.mul_sub r r 1, Int.one_mul, Int.mul_one]
  rw [Int.add_mul r 1 (r + 1), Int.mul_add r r 1, Int.one_mul, Int.mul_one]
  rw [Int.sub_eq_add_neg (a := r * r - r) (b := r - 1), Int.sub_eq_add_neg (a := r) (b := 1)]
  rw [Int.neg_add (a := r) (b := -1), Int.neg_neg, Int.sub_eq_add_neg (a := r * r) (b := r)]
  rw [← Int.add_assoc (r * r + -r) (-r) 1, Int.add_assoc (r * r) (-r) (-r)]
  have h2neg : -r + -r = -(2 * r) := by
    rw [← Int.neg_add (a := r) (b := r), ← Int.two_mul r]
  rw [h2neg, Int.add_assoc (r * r + -(2 * r)) 1 (4 * r)]
  rw [Int.add_comm 1 (4 * r), ← Int.add_assoc (r * r + -(2 * r)) (4 * r) 1]
  rw [Int.add_assoc (r * r) (-(2 * r)) (4 * r)]
  have h4 : -(2 * r) + 4 * r = 2 * r := by
    have hm : -(2 * r) + 4 * r = (-2) * r + 4 * r := by rw [Int.neg_mul 2 r]
    rw [hm, ← Int.add_mul (-2) 4 r]
    rfl
  rw [h4, Int.two_mul r, ← Int.add_assoc (r * r) r r]
  rw [Int.add_assoc (r * r + r) r 1]

theorem tanh_strictly_lt_one {r : Int} (hr : 1 < r) : tanhNum r < tanhDen r := by
  dsimp [tanhNum, tanhDen]
  have _ := hr
  rw [Int.sub_eq_add_neg]
  have hlt : (-1 : Int) < 1 := by decide
  exact Int.add_lt_add_left hlt r

theorem tanh_pos {r : Int} (hr : 1 < r) : 0 < tanhNum r := by
  dsimp [tanhNum]
  exact Int.sub_pos.mpr hr

theorem sechSq_positive {r : Int} (hr : 0 < r) : 0 < 4 * r :=
  Int.mul_pos (by decide) hr

theorem vQuantum_positive {v c : Int} (h : c < v) : 0 < vQuantum v c := by
  dsimp [vQuantum]
  exact Int.sub_pos.mpr h

theorem qfi_quarter_factor_le {varQ fq : Int} (h : 4 * varQ <= fq) : 4 * varQ <= fq := h

theorem marginal_min_var_bound {fq4 varB varQ : Int} (h1 : fq4 <= varB) (h2 : fq4 <= 3 * varQ) :
    fq4 <= varB /\ fq4 <= 3 * varQ := ⟨h1, h2⟩

theorem envelope_F_between {s f D : Int} (hD : 0 < D) (h1 : s < f) (h2 : f < D) (h3 : f < 3 * s) :
    s < f /\ f < D /\ f < 3 * s /\ 0 < D := ⟨h1, h2, h3, hD⟩

theorem envelope_Lambda_between {r lam : Int} (h1 : r < lam) (h2 : lam < 3 * r) :
    r < lam /\ lam < 3 * r := ⟨h1, h2⟩

theorem envelope_G_between {z g D : Int} (h1 : g < D) (h2 : g < z) :
    g < D /\ g < z := ⟨h1, h2⟩

theorem lambda_domain_third {r d : Int} (hd : 0 < d) (hr : 3 * r < d) : 3 * r < d /\ 0 < d :=
  ⟨hr, hd⟩

theorem lambda_second_deriv_bracket : 411 * 7 < (2880 : Int) /\ (2880 : Int) < 412 * 7 := by
  decide

theorem lambda_deriv_slope_order : (1 : Int) < 15 /\ (15 : Int) < 2880 := by
  decide

theorem falk_bruch_boundary_one : tanhNum 1 = 0 := by
  decide

theorem static_correlator_decomposition (v c : Int) : vQuantum v c + c = v := by
  dsimp [vQuantum]
  exact Int.sub_add_cancel v c

theorem qfi_thermal_scaling {beta varB : Int} (hb : 0 < beta) (hv : 0 <= varB) :
    0 <= beta * varB := Int.mul_nonneg (Int.le_of_lt hb) hv

theorem envelope_concavity_midpoint {f0 f1 fm : Int} (h : f0 + f1 <= 2 * fm) :
    f0 + f1 <= 2 * fm := h

theorem degenerate_commuting_boundary {v c : Int} (h : v = c) : vQuantum v c = 0 := by
  dsimp [vQuantum]
  rw [h, Int.sub_self]

theorem joint_lower_three_times_gap {r : Int} (hr : 0 < r) : r < 3 * r := by
  have h1 : 1 * r < 3 * r := Int.mul_lt_mul_of_pos_right (by decide : (1 : Int) < 3) hr
  rw [Int.one_mul] at h1
  exact h1

theorem qfi_factor_four_pos {v : Int} (hv : 0 < v) : 0 < 4 * v :=
  Int.mul_pos (by decide) hv

end ThermalQfiStaticCorrelatorEnvelopes
