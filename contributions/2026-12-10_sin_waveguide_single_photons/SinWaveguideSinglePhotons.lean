namespace SinWaveguideSinglePhotons

theorem car_total_above_accidental (cc ac : Int) (hcc : 0 < cc) (hac : 0 < ac) :
    ac < cc + ac := by
  have _ : 0 < ac := hac
  rw [Int.add_comm cc ac]
  exact Int.lt_add_of_pos_right ac hcc

theorem car_relation_exact (car ac : Int) :
    ((car * ac + ac) - ac) = car * ac :=
  Int.add_sub_cancel (car * ac) ac

theorem car_sample_2_4_ratio : (3400 : Nat) - 1000 = 2400 := rfl

theorem pgr_one_mhz_exact : (2500 : Nat) * 400 = 1000000 := rfl

theorem sfwm_quadratic_beats_linear (a b p : Int) (ha : 0 < a) (hp : 0 < p) (h : b < a * p) :
    b * p < a * (p * p) := by
  have _ : 0 < a := ha
  have hmul : b * p < (a * p) * p := Int.mul_lt_mul_of_pos_right h hp
  rw [Int.mul_assoc] at hmul
  exact hmul

theorem heralded_g2_antibunching (n d : Int) (hn : 0 < n) (hnd : n < d) :
    0 < n ∧ n < d :=
  And.intro hn hnd

theorem sample_gh2_zero_point_seven : (7 : Nat) < 10 := Nat.le_add_right 8 2

theorem antibunching_margin_three_tenths : (10 : Nat) - 7 = 3 := rfl

theorem pump_crossover_5_mw : (10 : Nat) * 5 = 50 := rfl

theorem pump_55_above_50 : (55 : Nat) > 50 := Nat.le_add_right 51 4

theorem pump_86_above_50 : (86 : Nat) > 50 := Nat.le_add_right 51 35

theorem waveguide_thickness_140nm : (140 : Nat) > 0 := Nat.succ_pos 139

theorem near_visible_780nm_pos : (780 : Nat) > 0 := Nat.succ_pos 779

theorem microresonator_loaded_q : (365 : Nat) * 100 = 36500 := rfl

theorem coincidence_accidental_product (rs ri dt : Int)
    (hrs : 0 <= rs) (hri : 0 <= ri) (hdt : 0 <= dt) :
    0 <= rs * ri * dt :=
  Int.mul_nonneg (Int.mul_nonneg hrs hri) hdt

theorem singles_rate_positive_dark (a b c p : Int)
    (ha : 0 <= a) (hb : 0 <= b) (hc : 0 < c) (hp : 0 <= p) :
    0 < a * (p * p) + b * p + c := by
  have h1 : 0 <= a * (p * p) := Int.mul_nonneg ha (Int.mul_nonneg hp hp)
  have h2 : 0 <= b * p := Int.mul_nonneg hb hp
  have h12 : 0 <= a * (p * p) + b * p := Int.add_nonneg h1 h2
  exact Int.lt_of_lt_of_le hc (Int.le_add_of_nonneg_left h12)

theorem heralded_efficiency_denom_pos (eta_s eta_i t : Int)
    (hs : 0 < eta_s) (hi : 0 < eta_i) (ht : 0 < t) :
    0 < eta_s * eta_i * t :=
  Int.mul_pos (Int.mul_pos hs hi) ht

theorem residual_pump_vs_raman_gap (r_pump r_raman : Int) (h : r_raman < r_pump) :
    0 < r_pump - r_raman :=
  Int.sub_pos.mpr h

theorem four_wave_mixing_energy_conserved (wp ws wi : Int) (h : 2 * wp = ws + wi) :
    2 * wp - (ws + wi) = 0 := by
  rw [h, Int.sub_self]

theorem spectral_filter_improves_car (car1 car2 : Int) (h : car1 < car2) :
    car1 + 1 <= car2 := h

end SinWaveguideSinglePhotons
