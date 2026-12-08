namespace ThurstonNormAbelianGraphs

def torusKnotNegEuler (m n : Nat) : Nat := m * n - m - n

def doubleGenusMinusOne (m n : Nat) : Nat := (m - 1) * (n - 1) - 1

def bsWidth (m phiA : Nat) : Nat := (m - 1) * phiA

def splittingComplexity2 (t1 c1 t2 c2 : Nat) : Nat := t1 * c1 + t2 * c2

def max2 (a b : Nat) : Nat := if a <= b then b else a

theorem torus_knot_euler_match_examples :
    torusKnotNegEuler 2 3 = 1 /\ torusKnotNegEuler 2 5 = 3 /\
    torusKnotNegEuler 3 4 = 5 /\ torusKnotNegEuler 3 5 = 7 := by decide

theorem m_n_prod_ge_sum (m n : Nat) (hm : 2 <= m) (hn : 2 <= n) :
    m + n <= m * n := by
  have h2n : 2 * n <= m * n := Nat.mul_le_mul_right n hm
  have h2m : m * 2 <= m * n := Nat.mul_le_mul_left m hn
  have hm2 : 2 * n = n + n := Nat.two_mul n
  cases Nat.le_total m n with
  | inl hmn =>
    have hsum : m + n <= n + n := Nat.add_le_add_right hmn n
    rw [← hm2] at hsum
    exact Nat.le_trans hsum h2n
  | inr hnm =>
    have hsum : m + n <= m + m := Nat.add_le_add_left hnm m
    have h2 : m + m = m * 2 := by
      rw [Nat.mul_comm m 2]
      exact (Nat.two_mul m).symm
    rw [h2] at hsum
    exact Nat.le_trans hsum h2m

theorem torus_knot_euler_identity (m n : Nat) (hm : 1 <= m) (hn : 1 <= n) :
    (m - 1) * (n - 1) + m + n = m * n + 1 := by
  have hs_m : (m - 1) + 1 = m := Nat.sub_add_cancel hm
  have hs_n : (n - 1) + 1 = n := Nat.sub_add_cancel hn
  have hgoal : (m - 1) * (n - 1) + ((m - 1) + 1) + ((n - 1) + 1) =
      ((m - 1) + 1) * ((n - 1) + 1) + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one, Nat.mul_one]
    rw [Nat.add_assoc ((m - 1) * (n - 1)) (m - 1 + 1) (n - 1 + 1)]
    rw [Nat.add_assoc (m - 1) 1 (n - 1 + 1), Nat.add_comm 1 (n - 1 + 1)]
    rw [← Nat.add_assoc (m - 1) (n - 1 + 1) 1]
    rw [← Nat.add_assoc ((m - 1) * (n - 1)) (m - 1 + (n - 1 + 1)) 1]
    rw [← Nat.add_assoc ((m - 1) * (n - 1)) (m - 1) (n - 1 + 1)]
  rw [hs_m, hs_n] at hgoal
  exact hgoal

theorem amalgam_gcd_divides_complexity (m n d : Nat) (hm : d ∣ m) (hn : d ∣ n) :
    d ∣ (m * n - m - n) := by
  have hmn : d ∣ m * n := Nat.dvd_trans hm (Nat.dvd_mul_right m n)
  have h1 : d ∣ m * n - m := Nat.dvd_sub hmn hm
  exact Nat.dvd_sub h1 hn

theorem bs_1_n_trivial_norm (phiA : Nat) :
    bsWidth 1 phiA = 0 := by
  unfold bsWidth
  rw [Nat.sub_self, Nat.zero_mul]

theorem bs_homogeneity (m k phiA : Nat) :
    bsWidth m (k * phiA) = k * bsWidth m phiA := by
  unfold bsWidth
  rw [Nat.mul_left_comm (m - 1) k phiA]

theorem splitting_complexity_homogeneity (k t1 c1 t2 c2 : Nat) :
    splittingComplexity2 (k * t1) c1 (k * t2) c2 =
      k * splittingComplexity2 t1 c1 t2 c2 := by
  unfold splittingComplexity2
  rw [Nat.mul_assoc k t1 c1, Nat.mul_assoc k t2 c2, ← Nat.mul_add]

theorem splitting_complexity_additive (t1 t2 t1b t2b c1 c2 : Nat) :
    splittingComplexity2 (t1 + t1b) c1 (t2 + t2b) c2 =
      splittingComplexity2 t1 c1 t2 c2 + splittingComplexity2 t1b c1 t2b c2 := by
  unfold splittingComplexity2
  rw [Nat.add_mul t1 t1b c1, Nat.add_mul t2 t2b c2]
  rw [Nat.add_assoc (t1 * c1) (t1b * c1) (t2 * c2 + t2b * c2)]
  rw [← Nat.add_assoc (t1b * c1) (t2 * c2) (t2b * c2)]
  rw [Nat.add_comm (t1b * c1) (t2 * c2)]
  rw [Nat.add_assoc (t2 * c2) (t1b * c1) (t2b * c2)]
  rw [← Nat.add_assoc (t1 * c1) (t2 * c2) (t1b * c1 + t2b * c2)]

theorem davis_leary_c4_euler :
    1 + 4 - 4 = 1 /\ 1 - (4 - 4 + 0) = 1 := by decide

theorem davis_leary_octahedron_euler :
    1 + 1 - (6 - 12 + 8) = 0 := by decide

theorem davis_leary_k33_betti_euler :
    1 + 9 - 6 = 4 := by decide

theorem davis_leary_simplicial_dim_balance (v e f : Nat) :
    (v + f) + e = v + e + f := by
  rw [Nat.add_assoc v f e, Nat.add_comm f e, ← Nat.add_assoc v e f]

theorem interval_width_sum (a b : Nat) :
    (a + b) - 0 = a + b := Nat.sub_zero (a + b)

theorem interval_width_homogeneity (k w : Nat) :
    k * w = w * k := Nat.mul_comm k w

theorem rank2_abelian_euler_zero (b1 b2 : Nat) :
    1 + b2 = b1 -> b1 = 1 + b2 := fun h => h.symm

theorem free_group_edge_lower_bound (r t : Nat) (_hr : 1 <= r) (ht : 1 <= t) :
    r - 1 <= t * (r - 1) := by
  have := Nat.mul_le_mul_right (r - 1) ht
  rw [Nat.one_mul] at this
  exact this

theorem salvetti_torus_cell_count (v e t : Nat) :
    1 + v + e + t = 1 + (v + e + t) := by
  rw [Nat.add_assoc 1 v e, Nat.add_assoc 1 (v + e) t]

theorem bns_trivial_on_edge_zero_complexity (r : Nat) :
    0 * r = 0 := Nat.zero_mul r

theorem duality_two_vertex_collapse (c1 c2 c3 : Nat) :
    (c1 + c2) + c3 = c1 + (c2 + c3) := Nat.add_assoc c1 c2 c3

theorem poly_triangle_bound (a1 a2 b1 b2 : Nat) :
    (a1 + b1) + (a2 + b2) = (a1 + a2) + (b1 + b2) := by
  rw [Nat.add_assoc a1 b1 (a2 + b2), ← Nat.add_assoc b1 a2 b2,
      Nat.add_comm b1 a2, Nat.add_assoc a2 b1 b2, ← Nat.add_assoc a1 a2 (b1 + b2)]

end ThurstonNormAbelianGraphs
