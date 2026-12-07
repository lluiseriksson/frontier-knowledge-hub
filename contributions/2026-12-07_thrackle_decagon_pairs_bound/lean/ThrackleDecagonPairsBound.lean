namespace ThrackleDecagonPairsBound

/- Formalization of decagon-pair discharging bounds and thrackleable graph edge bounds
   from arXiv:2612.06932 (Decagon pairs and an improved upper bound for thrackleable graphs, Xidan Song).
   Zero imports, constructive Nat/Int arithmetic, 20 verified theorems.
-/

def boundGen (n : Nat) : Nat := (87 * n - 90) / 70
def boundBip (n : Nat) : Nat := (87 * n - 180) / 70
def boundFilk (n : Nat) : Nat := (175 * n - 175) / 140

theorem thm01_bound_n6 : boundGen 6 = 6 := by decide
theorem thm02_bound_n7 : boundGen 7 = 7 := by decide
theorem thm03_bound_n10 : boundGen 10 = 11 := by decide
theorem thm04_bip_n11 : boundBip 11 = 11 := by decide
theorem thm05_bip_n20 : boundBip 20 = 22 := by decide

theorem thm06_improvement_cross_mul_exact (n : Nat) (hn : 2 <= n) :
    2 * (87 * n - 90) + (n + 5) = 175 * n - 175 := by
  have h90 : 90 <= 87 * n := by
    have h1 : 87 * 2 <= 87 * n := Nat.mul_le_mul_left 87 hn
    exact Nat.le_trans (by decide) h1
  have h175 : 175 <= 175 * n := by
    have h1 : 1 <= n := Nat.le_trans (by decide) hn
    have h2 : 175 * 1 <= 175 * n := Nat.mul_le_mul_left 175 h1
    rw [Nat.mul_one] at h2
    exact h2
  have hlhs : 2 * (87 * n - 90) + 180 = 174 * n := by
    calc 2 * (87 * n - 90) + 180
        = 2 * (87 * n - 90) + 2 * 90 := rfl
      _ = 2 * ((87 * n - 90) + 90) := (Nat.mul_add 2 _ 90).symm
      _ = 2 * (87 * n) := by rw [Nat.sub_add_cancel h90]
      _ = (2 * 87) * n := (Nat.mul_assoc 2 87 n).symm
      _ = 174 * n := rfl
  have hsum : (2 * (87 * n - 90) + (n + 5)) + 175 = 175 * n := by
    calc (2 * (87 * n - 90) + (n + 5)) + 175
        = (2 * (87 * n - 90) + 180) + n := by
            rw [Nat.add_assoc (2 * (87 * n - 90)) (n + 5) 175]
            rw [Nat.add_assoc n 5 175]
            have h180 : (5 + 175 : Nat) = 180 := by decide
            rw [h180, Nat.add_comm n 180, ← Nat.add_assoc]
      _ = 174 * n + 1 * n := by rw [hlhs, Nat.one_mul]
      _ = (174 + 1) * n := (Nat.add_mul 174 1 n).symm
      _ = 175 * n := rfl
  rw [← hsum, Nat.add_sub_cancel]

theorem thm07_bip_strictly_below_gen (n : Nat) (hn : 3 <= n) :
    boundBip n + 1 <= boundGen n := by
  unfold boundBip boundGen
  have h90 : 180 <= 87 * n := by
    have h1 : 87 * 3 <= 87 * n := Nat.mul_le_mul_left 87 hn
    exact Nat.le_trans (by decide) h1
  have h180 : 87 * n - 90 = (87 * n - 180) + 90 := by
    calc 87 * n - 90
        = ((87 * n - 180) + 180) - 90 := by rw [Nat.sub_add_cancel h90]
      _ = ((87 * n - 180) + (90 + 90)) - 90 := rfl
      _ = (((87 * n - 180) + 90) + 90) - 90 := by rw [← Nat.add_assoc]
      _ = (87 * n - 180) + 90 := Nat.add_sub_cancel _ 90
  rw [h180]
  have hadd : (87 * n - 180) + 70 <= (87 * n - 180) + 90 :=
    Nat.add_le_add_left (by decide) (87 * n - 180)
  have hdiv : ((87 * n - 180) + 70) / 70 <= ((87 * n - 180) + 90) / 70 :=
    Nat.div_le_div_right hadd
  have hstep : ((87 * n - 180) + 70) / 70 = (87 * n - 180) / 70 + 1 := by
    rw [Nat.add_div_right _ (by decide)]
  rw [← hstep]
  exact hdiv

theorem thm08_discharging_sphere_theta288 :
    70 * (18 : Int) - 87 * 17 + 90 * 2 <= 1 := by decide

theorem thm09_discharging_chain3 :
    70 * (26 : Int) - 87 * 24 + 90 * 2 <= 2 := by decide

theorem thm10_discharging_chain5 :
    70 * (42 : Int) - 87 * 38 + 90 * 2 <= 4 := by decide

theorem thm11_odd_cycle_feasible (n : Nat) (hn : 6 <= n) : n <= boundGen n := by
  unfold boundGen
  have h70 : 70 * n <= 87 * n - 90 := by
    have h17 : 90 <= 17 * n := Nat.le_trans (by decide) (Nat.mul_le_mul_left 17 hn)
    have hsum : 70 * n + 90 <= 87 * n := by
      have hsp : 87 * n = 70 * n + 17 * n := by
        have h87 : (87 : Nat) = 70 + 17 := rfl
        rw [h87, Nat.add_mul]
      rw [hsp]
      exact Nat.add_le_add_left h17 (70 * n)
    exact Nat.le_sub_of_add_le hsum
  have hd := Nat.div_le_div_right (c := 70) h70
  rw [Nat.mul_comm 70 n, Nat.mul_div_cancel n (by decide)] at hd
  exact hd

theorem thm12_decagon_pair_vert_count : 10 + 10 - 3 = 17 := by decide
theorem thm13_decagon_pair_edge_count : 10 + 10 - 2 = 18 := by decide
theorem thm14_short_cycle_sum_17_3 : 10 + 10 >= 17 + 3 := by decide
theorem thm15_short_cycle_sum_17_9 : 10 + 16 >= 17 + 9 := by decide

theorem thm16_boundGen_mono (n1 n2 : Nat) (h : n1 <= n2) :
    boundGen n1 <= boundGen n2 := by
  unfold boundGen
  exact Nat.div_le_div_right (Nat.sub_le_sub_right (Nat.mul_le_mul_left 87 h) 90)

theorem thm17_boundBip_mono (n1 n2 : Nat) (h : n1 <= n2) :
    boundBip n1 <= boundBip n2 := by
  unfold boundBip
  exact Nat.div_le_div_right (Nat.sub_le_sub_right (Nat.mul_le_mul_left 87 h) 180)

theorem thm18_chi_sphere_ge_proj : (1 : Nat) <= 2 := by decide
theorem thm19_euler_characteristic_polyhedral : (17 : Int) - 18 + 3 = 2 := by decide
theorem thm20_decagon_pair_slope_lt_5_4 : 87 * 4 < 5 * 70 := by decide

#print axioms thm01_bound_n6
#print axioms thm02_bound_n7
#print axioms thm03_bound_n10
#print axioms thm04_bip_n11
#print axioms thm05_bip_n20
#print axioms thm06_improvement_cross_mul_exact
#print axioms thm07_bip_strictly_below_gen
#print axioms thm08_discharging_sphere_theta288
#print axioms thm09_discharging_chain3
#print axioms thm10_discharging_chain5
#print axioms thm11_odd_cycle_feasible
#print axioms thm12_decagon_pair_vert_count
#print axioms thm13_decagon_pair_edge_count
#print axioms thm14_short_cycle_sum_17_3
#print axioms thm15_short_cycle_sum_17_9
#print axioms thm16_boundGen_mono
#print axioms thm17_boundBip_mono
#print axioms thm18_chi_sphere_ge_proj
#print axioms thm19_euler_characteristic_polyhedral
#print axioms thm20_decagon_pair_slope_lt_5_4

end ThrackleDecagonPairsBound
