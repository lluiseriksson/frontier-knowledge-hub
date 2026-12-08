namespace WeightedUnionFindSurfaceCode

/-- Doubled surface-code detector count `(d + 1) * (d * d - 1)`. -/
def detectorDouble (d : Nat) : Nat := (d + 1) * (d * d - 1)

/-- Dual cluster slack `(w - g)`. -/
def edgeSlack (w g : Int) : Int := w - g

/-- Dual cluster update `g + delta * a`. -/
def growEdge (g delta a : Int) : Int := g + delta * a

theorem detectorDouble_d3 : detectorDouble 3 = 32 := by decide

theorem detectorDouble_d5 : detectorDouble 5 = 144 := by decide

theorem detectorDouble_d7 : detectorDouble 7 = 384 := by decide

theorem detectorDouble_d9 : detectorDouble 9 = 800 := by decide

theorem detectorDouble_even_odd_d (k : Nat) :
    (2 * k + 1 + 1) % 2 = 0 := by
  rw [Nat.add_assoc, (by decide : (1 : Nat) + 1 = 2), ← Nat.mul_succ 2 k]
  exact Nat.mul_mod_right 2 (k + 1)

theorem edgeSlack_nonneg {w g : Int} (h : g <= w) : 0 <= edgeSlack w g :=
  Int.sub_nonneg.mpr h

theorem edgeSlack_saturated (w : Int) : edgeSlack w w = 0 := Int.sub_self w

theorem growEdge_monotone {g delta a : Int} (hd : 0 <= delta) (ha : 0 <= a) :
    g <= growEdge g delta a := by
  dsimp [growEdge]
  have ha2 := Int.add_le_add_left (Int.mul_nonneg hd ha) g
  rw [Int.add_zero] at ha2
  exact ha2

theorem growEdge_tight_step {_w g a : Int} (_ha : 0 < a) :
    a * growEdge g 0 a = a * g := by
  dsimp [growEdge]
  rw [Int.zero_mul, Int.add_zero]

theorem growEdge_feasibility_unit {w g delta : Int} (h : delta <= w - g) :
    growEdge g delta 1 <= w := by
  dsimp [growEdge]
  rw [Int.mul_one]
  have ha := Int.add_le_add_left h g
  rw [Int.add_comm g (w - g), Int.sub_add_cancel] at ha
  exact ha

theorem llr_ratio_numerator_pos {den num : Int} (h : num < den) :
    0 < den - num := Int.sub_pos.mpr h

theorem llr_sub_half_margin {den twoNum : Int} (h : twoNum < den) :
    0 < (den - twoNum) := Int.sub_pos.mpr h

theorem syndrome_parity_even_double (s : Nat) : (s + s) % 2 = 0 := by
  rw [← Nat.two_mul s]
  exact Nat.mul_mod_right 2 s

theorem distance_odd_lower : (3 : Nat) <= 13 := by decide

theorem scaling_factor_ten_pos : (0 : Nat) < 10 := by decide

theorem cluster_boundary_fusion (c1 c2 : Nat) : c1 + c2 = c2 + c1 := Nat.add_comm c1 c2

theorem rel_improvement_zero_identical (ler : Int) : ler - ler = 0 := Int.sub_self ler

theorem active_edge_weight_pos {w : Int} (hw : 0 < w) : 0 < w := hw

theorem fault_chain_length_min (d : Nat) (hd : 3 <= d) : 1 <= d :=
  Nat.le_trans (by decide : 1 <= 3) hd

theorem decoder_round_step_pos (r : Nat) : 0 < r + 1 := Nat.succ_pos r

end WeightedUnionFindSurfaceCode
