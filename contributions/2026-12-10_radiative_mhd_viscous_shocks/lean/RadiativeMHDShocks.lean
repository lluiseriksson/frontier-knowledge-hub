-- Constructive Init-only formalization for arXiv:2612.09845 (Radiative MHD Shocks & EOS)

namespace RadiativeMHDShocks

def presScaled (R a v th : Int) : Int := 3 * R * th + a * v * (th * th * th * th)

def dedvScaled (a v th : Int) : Int := 3 * a * v * (th * th * th * th)

def dpdthScaled (R a v th : Int) : Int := 3 * R + 4 * a * v * (th * th * th)

theorem maxwell_radiative_identity (R a v th : Int) :
    th * dpdthScaled R a v th - presScaled R a v th = dedvScaled a v th := by
  dsimp [dpdthScaled, presScaled, dedvScaled]
  rw [Int.mul_add, Int.sub_eq_add_neg, Int.neg_add]
  have t1 : th * (3 * R) = 3 * R * th := by ac_rfl
  have t2 : th * (4 * a * v * (th * th * th)) = 4 * (a * v * (th * th * th * th)) := by ac_rfl
  have c4 : 4 * (a * v * (th * th * th * th)) =
      3 * (a * v * (th * th * th * th)) + a * v * (th * th * th * th) := by
    have h4 : (4 : Int) = 3 + 1 := rfl
    rw [h4, Int.add_mul, Int.one_mul]
  have c3 : 3 * a * v * (th * th * th * th) = 3 * (a * v * (th * th * th * th)) := by ac_rfl
  rw [t1, t2, c4, c3]
  refine Eq.trans (b := 3 * (a * v * (th * th * th * th)) +
      ((3 * R * th + -(3 * R * th)) +
       (a * v * (th * th * th * th) + -(a * v * (th * th * th * th))))) ?_ ?_
  · ac_rfl
  · rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem gibbs_pressure_energy_sum (R a v th : Int) :
    dedvScaled a v th + presScaled R a v th =
      3 * R * th + 4 * a * v * (th * th * th * th) := by
  dsimp [dedvScaled, presScaled]
  have c4 : 4 * a = 3 * a + a := by
    have h4 : (4 : Int) = 3 + 1 := rfl
    rw [h4, Int.add_mul, Int.one_mul]
  rw [c4, Int.add_mul, Int.add_mul]
  ac_rfl

theorem heat_cap_rad_pos (cv a v th : Int)
    (hc : 0 < cv) (ha : 0 <= a) (hv : 0 <= v) (hth : 0 <= th) :
    0 < cv + 4 * a * v * (th * th * th) := by
  have h1 : 0 <= 4 * a * v * (th * th * th) :=
    Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (by decide) ha) hv)
      (Int.mul_nonneg (Int.mul_nonneg hth hth) hth)
  exact Int.add_pos_of_pos_of_nonneg hc h1

theorem total_energy_lower_bound (e u2 w2 vb2 : Int)
    (hu : 0 <= u2) (hw : 0 <= w2) (hb : 0 <= vb2) :
    2 * e <= 2 * e + (u2 + w2 + vb2) := by
  have hnn : 0 <= u2 + w2 + vb2 := Int.add_nonneg (Int.add_nonneg hu hw) hb
  have h1 := Int.add_le_add_left hnn (2 * e)
  rw [Int.add_zero] at h1
  exact h1

theorem pressure_pos_scaled (R a v th : Int)
    (hR : 0 < R) (ha : 0 <= a) (hv : 0 <= v) (hth : 0 < th) :
    0 < presScaled R a v th := by
  dsimp [presScaled]
  have h1 : 0 < 3 * R * th := Int.mul_pos (Int.mul_pos (by decide) hR) hth
  have hth0 : 0 <= th := Int.le_of_lt hth
  have h2 : 0 <= a * v * (th * th * th * th) :=
    Int.mul_nonneg (Int.mul_nonneg ha hv)
      (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hth0 hth0) hth0) hth0)
  exact Int.add_pos_of_pos_of_nonneg h1 h2

theorem gruneisen_lower_rad (cv x : Int) (hcv : 0 < cv) :
    3 * cv + 4 * x <= 4 * (cv + x) := by
  rw [Int.mul_add]
  have h4 : 4 * cv = 3 * cv + cv := by
    have c4 : (4 : Int) = 3 + 1 := rfl
    rw [c4, Int.add_mul, Int.one_mul]
  have hle : 3 * cv + 4 * x <= 3 * cv + 4 * x + cv := by
    have h0 := Int.add_le_add_left (Int.le_of_lt hcv) (3 * cv + 4 * x)
    rw [Int.add_zero] at h0
    exact h0
  have heq : 3 * cv + 4 * x + cv = 3 * cv + cv + 4 * x := by ac_rfl
  rw [h4, ← heq]
  exact hle

theorem gruneisen_upper_ideal (cv y : Int) (hcv : 0 <= cv) (hy : 0 <= y) :
    3 * cv + 4 * y <= 5 * (cv + y) := by
  have hd : 0 <= 2 * cv + y := Int.add_nonneg (Int.mul_nonneg (by decide) hcv) hy
  have h1 := Int.add_le_add_left hd (3 * cv + 4 * y)
  rw [Int.add_zero] at h1
  have hr : 3 * cv + 4 * y + (2 * cv + y) = 5 * (cv + y) := by
    have c5 : (5 : Int) = 3 + 2 := rfl
    have c5b : (5 : Int) = 4 + 1 := rfl
    rw [Int.mul_add]
    have ha : 5 * cv = 3 * cv + 2 * cv := by rw [c5, Int.add_mul]
    have hb : 5 * y = 4 * y + y := by rw [c5b, Int.add_mul, Int.one_mul]
    rw [ha, hb]
    ac_rfl
  rw [hr] at h1
  exact h1

theorem inflec_barrier_pos (dp c2 dv : Int) (hdp : 0 <= dp) (hc2 : 0 < c2) (hdv : 0 < dv) :
    0 < dp * (dv * dv * dv * dv) + c2 := by
  have hdv4 : 0 <= dv * dv * dv * dv := by
    have h0 := Int.le_of_lt hdv
    exact Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg h0 h0) h0) h0
  exact Int.add_pos_of_nonneg_of_pos (Int.mul_nonneg hdp hdv4) hc2

theorem magnetic_energy_sq_nonneg (b1 b2 : Int) : 0 <= b1 * b1 + b2 * b2 := by
  have sq : ∀ z : Int, 0 <= z * z := fun z => by
    cases z with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n =>
      rw [Int.negSucc_mul_negSucc]
      exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.add_nonneg (sq b1) (sq b2)

theorem internal_energy_pos (cv a v th : Int)
    (hc : 0 < cv) (ha : 0 <= a) (hv : 0 <= v) (hth : 0 < th) :
    0 < cv * th + a * v * (th * th * th * th) := by
  have hth0 := Int.le_of_lt hth
  have h1 := Int.mul_pos hc hth
  have h2 := Int.mul_nonneg (Int.mul_nonneg ha hv)
    (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hth0 hth0) hth0) hth0)
  exact Int.add_pos_of_pos_of_nonneg h1 h2

theorem entropy_cond_th_pos (th : Int) (h : 0 < th) : 0 <= th := Int.le_of_lt h

theorem viscosity_delta0_bound (m0 d : Int) (hm : 0 <= m0) (hd : 0 <= d) : 0 <= d * m0 :=
  Int.mul_nonneg hd hm

theorem flux_conservation_v (v u : Int) : (v + u) - u = v := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem rad_const_fourth_power_even (th : Int) :
    (-th) * (-th) * ((-th) * (-th)) = th * th * (th * th) := by
  rw [Int.neg_mul_neg]

theorem gibbs_eos_sample : presScaled 2 1 3 2 = 2 * (3 * 2) + 48 := by decide

theorem maxwell_eos_sample :
    2 * dpdthScaled 2 1 3 2 - presScaled 2 1 3 2 = dedvScaled 1 3 2 := by decide

theorem eos_adiabatic_sign (num den : Int) (hn : 0 < num) (hd : 0 < den) :
    0 < num * den := Int.mul_pos hn hd

theorem specific_vol_pos_shift (v c : Int) (hc : c < v) : 0 < v - c :=
  Int.sub_pos.mpr hc

theorem shock_speed_gap (s1 s2 : Int) (h : s1 <= s2) : 0 <= s2 - s1 :=
  Int.sub_nonneg.mpr h

theorem rankine_hugoniot_balance (fL fR s uL uR : Int) (h : fR - fL = s * (uR - uL)) :
    fR - fL - s * (uR - uL) = 0 := by
  rw [h, Int.sub_self]

#print axioms maxwell_radiative_identity
#print axioms gruneisen_upper_ideal
#print axioms inflec_barrier_pos

end RadiativeMHDShocks
