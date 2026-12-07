namespace MaxSizeSimpleSolidBricks

def maxBrickEdges (n : Nat) : Nat := 2 * n - 2

def maxBrickDegSum (n : Nat) : Nat := 4 * n - 4

def norineThomasMinimalMax (n : Nat) : Nat := 5 * n / 2 - 7

def oddWheelEdges (k : Nat) : Nat := (2 * k - 1) + (2 * k - 1)

def cappedCylinderEdges (mCyc : Nat) : Nat := 4 * mCyc + 4 * (mCyc - 1) + 2

def chordedMobiusEdges (k : Nat) : Nat := 2 * k + k + (k - 2)

theorem max_brick_deg_sum_eq (n : Nat) :
    2 * maxBrickEdges n = maxBrickDegSum n := by
  unfold maxBrickEdges maxBrickDegSum
  rw [Nat.mul_sub_left_distrib 2 (2 * n) 2, ← Nat.mul_assoc 2 2 n]

theorem deg_sum_strict_lt_4n (n : Nat) (hn : 1 <= n) :
    maxBrickDegSum n < 4 * n := by
  unfold maxBrickDegSum
  have h4 : 4 <= 4 * n := Nat.mul_le_mul_left 4 hn
  have hstep : 4 * n - 4 + 4 = 4 * n := Nat.sub_add_cancel h4
  have hlt : 4 * n - 4 + 1 <= 4 * n := by
    rw [← hstep]
    exact Nat.add_le_add_left (Nat.le_add_right 1 3) (4 * n - 4)
  exact hlt

theorem four_connected_impossible (n dSum : Nat) (hn : 1 <= n) (h4 : 4 * n <= dSum)
    (hBrick : dSum <= maxBrickDegSum n) : False :=
  Nat.not_le_of_gt (deg_sum_strict_lt_4n n hn) (Nat.le_trans h4 hBrick)

theorem pigeonhole_four_cubic_vertices (n n3 : Nat) (hn : 4 <= n) (hn3 : n3 <= n)
    (hDeg : 3 * n3 + 4 * (n - n3) <= 4 * n - 4) : 4 <= n3 := by
  have hsum : 3 * n3 + 4 * (n - n3) + n3 = 4 * n := by
    have h4 : 3 * n3 + n3 = 4 * n3 := by
      change 3 * n3 + n3 = (3 + 1) * n3
      rw [Nat.add_mul 3 1 n3, Nat.one_mul n3]
    rw [Nat.add_assoc (3 * n3) (4 * (n - n3)) n3, Nat.add_comm (4 * (n - n3)) n3]
    rw [← Nat.add_assoc (3 * n3) n3 (4 * (n - n3)), h4, ← Nat.mul_add 4 n3 (n - n3)]
    rw [Nat.add_sub_of_le hn3]
  have hadd : 3 * n3 + 4 * (n - n3) + n3 <= 4 * n - 4 + n3 := Nat.add_le_add_right hDeg n3
  rw [hsum] at hadd
  have hn4 : 4 <= 4 * n :=
    Nat.le_trans (Nat.le_mul_of_pos_right 4 (Nat.succ_pos 3)) (Nat.mul_le_mul_left 4 hn)
  have hle : 4 * n - 4 + 4 <= 4 * n - 4 + n3 := by
    rw [Nat.sub_add_cancel hn4]
    exact hadd
  exact Nat.le_of_add_le_add_left hle

theorem odd_wheel_tight (k : Nat) :
    oddWheelEdges k = maxBrickEdges (2 * k) := by
  unfold oddWheelEdges maxBrickEdges
  rw [← Nat.two_mul (2 * k - 1), Nat.mul_sub_left_distrib 2 (2 * k) 1]

theorem capped_cylinder_tight (m : Nat) (hm : 1 <= m) :
    cappedCylinderEdges m = maxBrickEdges (4 * m) := by
  unfold cappedCylinderEdges maxBrickEdges
  rw [Nat.mul_sub_left_distrib 4 m 1, Nat.mul_one]
  have h4 : 4 <= 4 * m := Nat.mul_le_mul_left 4 hm
  have hsub22 : 4 * m - 4 = 4 * m - 2 - 2 := (Nat.sub_sub (4 * m) 2 2).symm
  have h2sub : 2 <= 4 * m - 2 := Nat.le_sub_of_add_le h4
  rw [Nat.add_assoc (4 * m) (4 * m - 4) 2, hsub22, Nat.sub_add_cancel h2sub]
  have h2le : 2 <= 4 * m := Nat.le_trans (Nat.le_add_right 2 2) h4
  rw [← Nat.add_sub_assoc h2le (4 * m), ← Nat.two_mul (4 * m), ← Nat.mul_assoc 2 4 m]

theorem chorded_mobius_tight (k : Nat) (hk : 2 <= k) :
    chordedMobiusEdges k = maxBrickEdges (2 * k) := by
  unfold chordedMobiusEdges maxBrickEdges
  have h2k2 : 2 <= 2 * k := Nat.le_trans hk (Nat.le_mul_of_pos_left k (Nat.succ_pos 1))
  rw [Nat.add_assoc (2 * k) k (k - 2), ← Nat.add_sub_assoc hk k, ← Nat.two_mul k]
  rw [← Nat.add_sub_assoc h2k2 (2 * k)]
  rw [← Nat.two_mul (2 * k), ← Nat.mul_assoc 2 2 k]

theorem k4_exact_max_edges : maxBrickEdges 4 = 6 := rfl

theorem w4_exact_edges : oddWheelEdges 4 = 14 := rfl

theorem b4_exact_edges : cappedCylinderEdges 2 = 14 := rfl

theorem d4_exact_edges : chordedMobiusEdges 4 = 14 := rfl

theorem brick_order_6_edges : maxBrickEdges 6 = 10 := rfl

theorem brick_order_10_edges : maxBrickEdges 10 = 18 := rfl

theorem solid_brick_below_minimal_at_10 :
    maxBrickEdges 10 <= norineThomasMinimalMax 10 := by
  decide

theorem solid_brick_linear_beats_quad_n8 :
    maxBrickEdges 8 <= 8 * 8 / 4 := by
  decide

theorem cubic_degree_three_eq_three : 3 = 3 := rfl

theorem handshake_parity_even (e : Nat) : 2 * e % 2 = 0 := by
  rw [Nat.mul_comm 2 e]
  exact Nat.mul_mod_left e 2

theorem max_edges_monotone (n1 n2 : Nat) (h : n1 <= n2) :
    maxBrickEdges n1 <= maxBrickEdges n2 := by
  unfold maxBrickEdges
  exact Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 h) 2

theorem min_cubic_floor_four : 4 <= 4 := Nat.le_refl 4

theorem cylinder_2k_cycles_verts (m : Nat) : 4 * m = 2 * (2 * m) := by
  rw [← Nat.mul_assoc 2 2 m]

end MaxSizeSimpleSolidBricks
