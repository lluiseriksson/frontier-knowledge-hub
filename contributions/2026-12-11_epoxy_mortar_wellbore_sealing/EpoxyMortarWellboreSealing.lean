namespace EpoxyMortarWellboreSealing

theorem porosity_compaction_over_five_x (p0 p1 : Nat) (h0 : p0 = 1139) (h1 : p1 = 196) :
    5 * p1 < p0 := by
  subst h0; subst h1; decide

theorem throat_reduction_exceeds_two_thirds (rn rd : Nat) (hrn : rn = 695) (hrd : rd = 1000) :
    2 * rd < 3 * rn := by
  subst hrn; subst hrd; decide

theorem peak_deviatoric_exceeds_forty_five (qn qd : Nat) (hqn : qn = 4940) (hqd : qd = 100) :
    45 * qd < qn := by
  subst hqn; subst hqd; decide

theorem pythagorean_friction_triple (c s d : Nat) (hc : c = 4) (hs : s = 3) (hd : d = 5) :
    c * c + s * s = d * d := by
  subst hc; subst hs; subst hd; decide

theorem mohr_coulomb_cleared_linear (q c cos_p sin_p sig3 den : Nat)
    (h : q * (den - sin_p) = 2 * c * cos_p + 2 * sig3 * sin_p)
    (hc : c = 12) (hcp : cos_p = 4) (hsp : sin_p = 3) (hs3 : sig3 = 20) (hd : den = 5) :
    q * 2 = 216 := by
  subst hc; subst hcp; subst hsp; subst hs3; subst hd; exact h

theorem mohr_coulomb_monotone_in_confining {c cos_p sin_p s1 s2 : Nat} (h : s1 <= s2) :
    2 * c * cos_p + 2 * s1 * sin_p <= 2 * c * cos_p + 2 * s2 * sin_p := by
  have hm : 2 * s1 * sin_p <= 2 * s2 * sin_p :=
    Nat.mul_le_mul_right sin_p (Nat.mul_le_mul_left 2 h)
  exact Nat.add_le_add_left hm (2 * c * cos_p)

theorem backbone_peak_identity (n_num n_den : Nat) (h : n_den < n_num) :
    n_num = (n_num - n_den) + n_den :=
  (Nat.sub_add_cancel (Nat.le_of_lt h)).symm

theorem coordination_interval (c_num : Nat) (h1 : 95 <= c_num) (h2 : c_num <= 96) :
    90 < c_num ∧ c_num < 100 :=
  ⟨Nat.lt_of_lt_of_le (by decide) h1, Nat.lt_of_le_of_lt h2 (by decide)⟩

theorem confining_pressure_range (sig : Nat) (h1 : 10 <= sig) (h2 : sig <= 30) :
    0 < sig ∧ sig <= 30 :=
  ⟨Nat.lt_of_lt_of_le (by decide) h1, h2⟩

theorem plastic_flow_ductile_regime (sig th : Nat) (hth : th = 10) (h : th <= sig) :
    10 <= sig := by
  subst hth; exact h

theorem strain_pct_bound (eps : Nat) (heps : eps = 30) :
    eps < 100 := by
  subst heps; decide

theorem stiffness_ratio_zero_pressure (r_num r_den : Nat) (hn : r_num = 604) (hd : r_den = 100) :
    6 * r_den < r_num := by
  subst hn; subst hd; decide

theorem porosity_drop_positive (p0 p1 : Nat) (h : p1 < p0) :
    0 < p0 - p1 :=
  Nat.sub_pos_of_lt h

theorem energy_scaling_monotone {e1 e2 q : Nat} (h : e1 <= e2) :
    e1 * q <= e2 * q :=
  Nat.mul_le_mul_right q h

theorem intact_volume_conservation (v_tot v_pore v_solid : Nat)
    (h : v_tot = v_pore + v_solid) :
    v_solid <= v_tot := by
  subst h; exact Nat.le_add_left v_solid v_pore

theorem exponential_decay_upper_step {a b : Nat} (h : a <= b) :
    100 + a <= 100 + b :=
  Nat.add_le_add_left h 100

theorem triaxial_mean_stress (sig1 sig3 p_three : Nat)
    (h : p_three = sig1 + 2 * sig3) (hs : sig3 <= sig1) :
    3 * sig3 <= p_three := by
  have h1 : sig3 + 2 * sig3 <= sig1 + 2 * sig3 := Nat.add_le_add_right hs (2 * sig3)
  have h2 : sig3 + 2 * sig3 = 3 * sig3 := by
    calc sig3 + 2 * sig3 = 1 * sig3 + 2 * sig3 := by rw [Nat.one_mul]
      _ = (1 + 2) * sig3 := (Nat.add_mul 1 2 sig3).symm
  rw [h2, ← h] at h1
  exact h1

theorem deviatoric_invariant_def (sig1 sig3 : Nat) (hs : sig3 <= sig1) :
    (sig1 - sig3) + sig3 = sig1 :=
  Nat.sub_add_cancel hs

theorem sealing_threshold_porosity (p_crit p_obs : Nat) (hc : p_crit = 200) (ho : p_obs = 196) :
    p_obs < p_crit := by
  subst hc; subst ho; decide

theorem stress_ratio_add (a b c : Nat) :
    (a + b) * c = a * c + b * c :=
  Nat.add_mul a b c

end EpoxyMortarWellboreSealing
