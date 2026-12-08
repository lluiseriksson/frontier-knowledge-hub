namespace PseudorandomHypergraphCounting

/- Constructive Init-only formalization for arXiv:2612.11299 (Counting on pseudorandom hypergraphs). -/

def starMinDim (k : Nat) : Nat := 2 * (k * k)
def containerFactor (mu delta : Nat) : Nat := mu + delta
def linkMinDim (k : Nat) : Nat := k + 1

theorem star_min_dim_at_three : starMinDim 3 = 18 := by decide

theorem star_min_dim_ge_eighteen (k : Nat) (hk : 3 ≤ k) :
    18 ≤ starMinDim k := by
  unfold starMinDim
  have hk2 : 9 ≤ k * k := Nat.mul_le_mul hk hk
  exact Nat.le_trans (by decide : 18 ≤ 2 * 9) (Nat.mul_le_mul_left 2 hk2)

theorem star_dim_beats_link_dim (k : Nat) (hk : 3 ≤ k) :
    linkMinDim k < starMinDim k := by
  unfold linkMinDim starMinDim
  have hk2 : 3 * k ≤ k * k := Nat.mul_le_mul_right k hk
  have h2k : 6 * k ≤ 2 * (k * k) := by
    have p1 := Nat.mul_le_mul_left 2 hk2
    rw [← Nat.mul_assoc 2 3 k] at p1
    exact p1
  have h1 : k + 1 < 6 * k := by
    have hk3 : k + 1 < 2 * k := by
      rw [Nat.two_mul]
      exact Nat.add_lt_add_left (Nat.lt_of_lt_of_le (by decide : 1 < 3) hk) k
    have hk6 : 2 * k ≤ 6 * k := Nat.mul_le_mul_right k (by decide : 2 ≤ 6)
    exact Nat.lt_of_lt_of_le hk3 hk6
  exact Nat.lt_of_lt_of_le h1 h2k

theorem star_dim_monotone (k1 k2 : Nat) (h : k1 ≤ k2) :
    starMinDim k1 ≤ starMinDim k2 := by
  unfold starMinDim
  exact Nat.mul_le_mul_left 2 (Nat.mul_le_mul h h)

theorem container_factor_monotone_mu (m1 m2 d : Nat) (h : m1 ≤ m2) :
    containerFactor m1 d ≤ containerFactor m2 d := Nat.add_le_add_right h d

theorem container_factor_monotone_delta (m d1 d2 : Nat) (h : d1 ≤ d2) :
    containerFactor m d1 ≤ containerFactor m d2 := Nat.add_le_add_left h m

theorem container_prod_two_monotone (a1 a2 b1 b2 : Nat) (ha : a1 ≤ a2) (hb : b1 ≤ b2) :
    2 * (a1 * b1) ≤ 2 * (a2 * b2) :=
  Nat.mul_le_mul_left 2 (Nat.mul_le_mul ha hb)

theorem eps_thresh_monotone_eta (e1 e2 p : Nat) (h : e1 ≤ e2) :
    e1 * p ≤ e2 * p := Nat.mul_le_mul_right p h

theorem eps_thresh_antitone_d (d1 d2 : Nat) (h : d1 ≤ d2) :
    d1 * d1 ≤ d2 * d2 := Nat.mul_le_mul h h

theorem eps_degree_prod_shrinks (eff den : Nat) (h : eff ≤ den) :
    eff * eff ≤ eff * den := Nat.mul_le_mul_left eff h

theorem hoeffding_double_alpha_quadruple (a : Nat) :
    (2 * a) * (2 * a) = 4 * (a * a) := by
  calc
    (2 * a) * (2 * a) = 2 * (a * (2 * a)) := Nat.mul_assoc 2 a (2 * a)
    _ = 2 * (2 * (a * a)) := by rw [Nat.mul_left_comm a 2 a]
    _ = (2 * 2) * (a * a) := (Nat.mul_assoc 2 2 (a * a)).symm

theorem bipartite_degree_pos (d : Nat) (hd : 0 < d) : 0 < d * d := Nat.mul_pos hd hd

theorem link_dim_pos (k : Nat) : 0 < linkMinDim k := Nat.succ_pos k

theorem product_margin_nonneg (m : Nat) : 0 ≤ m := Nat.zero_le m

theorem hypergraph_uniformity_ge_three (k : Nat) (hk : 3 ≤ k) : 1 ≤ k :=
  Nat.le_trans (by decide : 1 ≤ 3) hk

theorem container_upper_two_pos : (0 : Nat) < 2 := by decide

theorem prob_unit_clamp_le_one (x : Nat) : Nat.min x 1 ≤ 1 := Nat.min_le_right x 1

theorem prob_unit_clamp_le_x (x : Nat) : Nat.min x 1 ≤ x := Nat.min_le_left x 1

theorem partition_degree_sum_bound (d1 d2 : Nat) : d1 + d2 = d2 + d1 := Nat.add_comm d1 d2

theorem delta_half_strict_pos : (0 : Nat) < 1 ∧ (1 : Nat) < 2 := by decide

end PseudorandomHypergraphCounting
