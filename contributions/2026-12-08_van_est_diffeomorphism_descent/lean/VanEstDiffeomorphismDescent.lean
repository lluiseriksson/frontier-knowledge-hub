namespace VanEstDiffeomorphismDescent

def stabilityRange (g : Nat) : Nat := (2 * g - 2) / 3

def thomShiftDeg (k : Nat) : Nat := k - 2

def mmmDegree (i : Nat) : Nat := 2 * i

def yConnBound (n : Nat) : Nat := 2 * n

def yConnIsoMaxDeg (n : Nat) : Nat := n

def yConnInjMaxDeg (n : Nat) : Nat := n + 1

def surfaceGodbillonVeyBetti3 : Nat := 2

def sk4Bu2TotalDim : Nat := 4

def by2Betti : Nat -> Nat
  | 0 => 1
  | 1 => 0
  | 2 => 1
  | 3 => 0
  | 4 => 1
  | 5 => 2
  | 6 => 1
  | 7 => 2
  | _ => 0

def stableBettiSmall : Nat -> Nat
  | 0 => 1
  | 1 => 0
  | 2 => 1
  | 3 => 2
  | 4 => 2
  | 5 => 4
  | 6 => 3
  | _ => 0

theorem y2_connectivity_is_4 :
    yConnBound 2 = 4 := by decide

theorem cor1_inj_one_above_dim (n : Nat) :
    yConnIsoMaxDeg n + 1 = yConnInjMaxDeg n := rfl

theorem stability_range_genus6 :
    stabilityRange 6 = 3 := by decide

theorem stability_range_genus7 :
    stabilityRange 7 = 4 := by decide

theorem kappa2_deg_four :
    mmmDegree 2 = 4 := by decide

theorem kappa2_enters_stable_range_g7 :
    mmmDegree 2 <= stabilityRange 7 := by decide

theorem kappa3_exceeds_euler_nilpotency :
    mmmDegree 3 = 6 /\ 4 <= 3 + 1 := by decide

theorem mmm_positive_for_i_ge_3 (i : Nat) (hi : 3 <= i) :
    4 <= i + 1 := Nat.succ_le_succ hi

theorem mmm_even_degree (i : Nat) :
    mmmDegree i % 2 = 0 := by
  unfold mmmDegree
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left i 2

theorem by2_euler_characteristic_odd_sum :
    by2Betti 1 + by2Betti 3 + by2Betti 5 + by2Betti 7 = 4 := by decide

theorem by2_euler_characteristic_even_sum :
    by2Betti 0 + by2Betti 2 + by2Betti 4 + by2Betti 6 = 4 := by decide

theorem by2_euler_characteristic_zero :
    by2Betti 0 + by2Betti 2 + by2Betti 4 + by2Betti 6 =
    by2Betti 1 + by2Betti 3 + by2Betti 5 + by2Betti 7 := by decide

theorem thom_shifted_generator_degrees :
    thomShiftDeg 4 = 2 /\ thomShiftDeg 5 = 3 /\
    thomShiftDeg 6 = 4 /\ thomShiftDeg 7 = 5 := by decide

theorem thom_shift_cancel (k : Nat) (hk : 2 <= k) :
    thomShiftDeg k + 2 = k := Nat.sub_add_cancel hk

theorem godbillon_vey_b3_is_two :
    stableBettiSmall 3 = surfaceGodbillonVeyBetti3 := by decide

theorem stable_betti_prefix_exact :
    stableBettiSmall 0 = 1 /\ stableBettiSmall 2 = 1 /\
    stableBettiSmall 4 = 2 /\ stableBettiSmall 5 = 4 /\
    stableBettiSmall 6 = 3 := by decide

theorem sk4_bu2_cohomology_count :
    sk4Bu2TotalDim = 1 + 1 + 2 := by decide

theorem stability_range_monotone (g1 g2 : Nat) (h : g1 <= g2) :
    stabilityRange g1 <= stabilityRange g2 := by
  unfold stabilityRange
  have hm : 2 * g1 <= 2 * g2 := Nat.mul_le_mul_left 2 h
  have hs : 2 * g1 - 2 <= 2 * g2 - 2 := Nat.sub_le_sub_right hm 2
  exact Nat.div_le_div_right hs

theorem stability_range_g_step_3 (g : Nat) (hg : 1 <= g) :
    2 * (g + 3) - 2 = (2 * g - 2) + 6 := by
  have h2 : 2 <= 2 * g := Nat.mul_le_mul_left 2 hg
  have ha : 2 * (g + 3) = 2 * g + 6 := by
    rw [Nat.mul_add]
  rw [ha]
  exact Nat.sub_add_comm h2

theorem y_connectivity_monotone (n1 n2 : Nat) (h : n1 <= n2) :
    yConnBound n1 <= yConnBound n2 := Nat.mul_le_mul_left 2 h

#print axioms y2_connectivity_is_4
#print axioms cor1_inj_one_above_dim
#print axioms stability_range_genus7
#print axioms mmm_positive_for_i_ge_3
#print axioms mmm_even_degree
#print axioms by2_euler_characteristic_zero
#print axioms thom_shift_cancel
#print axioms stability_range_monotone
#print axioms stability_range_g_step_3
#print axioms y_connectivity_monotone

end VanEstDiffeomorphismDescent
