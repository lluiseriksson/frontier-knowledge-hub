namespace DeblaisNetworkSimplexOt

/-- Reduced cost `c - f - g` of a transport arc `(i, j)`. -/
def reducedCost (c f g : Int) : Int := c - f - g

/-- Box dual maximum slack bound `distSq - f - boxDualMax`. -/
def boxLowerBound (distSq f boxDualMax : Int) : Int := distSq - f - boxDualMax

/-- Shifted centered distance term `(x - d - y)^2`. -/
def shiftedSq (x d y : Int) : Int := ((x - d) - y) * ((x - d) - y)

theorem weak_duality_edge {p c f g : Int} (hp : 0 <= p) (hd : f + g <= c) :
    p * (f + g) <= p * c := Int.mul_le_mul_of_nonneg_left hd hp

theorem reducedCost_nonneg_of_dual {c f g : Int} (hd : f + g <= c) :
    0 <= reducedCost c f g := by
  dsimp [reducedCost]
  rw [Int.sub_eq_add_neg (a := c) (b := f), Int.sub_eq_add_neg (a := c + -f) (b := g)]
  rw [Int.add_assoc c (-f) (-g), ← Int.neg_add (a := f) (b := g)]
  rw [← Int.sub_eq_add_neg (a := c) (b := f + g)]
  exact Int.sub_nonneg.mpr hd

theorem complementary_slack_zero {p c f g : Int} (h : c - f - g = 0) :
    p * reducedCost c f g = 0 := by
  dsimp [reducedCost]
  rw [h, Int.mul_zero]

theorem dual_potential_shift_preserves_rc (c f g s t : Int) :
    reducedCost (c + s + t) (f + s) (g + t) = reducedCost c f g := by
  dsimp [reducedCost]
  rw [Int.sub_eq_add_neg (a := c + s + t) (b := f + s), Int.neg_add (a := f) (b := s)]
  rw [Int.add_assoc (c + s) t (-f + -s), Int.add_comm t (-f + -s)]
  rw [Int.add_assoc (-f) (-s) t, Int.add_comm (-s) t]
  rw [← Int.add_assoc (-f) t (-s), Int.add_comm (-f + t) (-s)]
  rw [← Int.add_assoc (c + s) (-s) (-f + t), Int.add_assoc c s (-s), Int.add_right_neg, Int.add_zero]
  rw [Int.sub_eq_add_neg (a := c + (-f + t)) (b := g + t), Int.neg_add (a := g) (b := t)]
  rw [← Int.add_assoc c (-f) t, Int.add_assoc (c + -f) t (-g + -t), Int.add_comm (-g) (-t)]
  rw [← Int.add_assoc t (-t) (-g), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := c) (b := f), ← Int.sub_eq_add_neg (a := c - f) (b := g)]

theorem affine_cost_shift_additive (c' s t f' g' : Int) (h : f' + g' <= c') :
    (f' + s) + (g' + t) <= (c' + s) + t := by
  have h1 := Int.add_le_add_right (Int.add_le_add_right h s) t
  rw [Int.add_assoc f' g' s, Int.add_comm g' s, ← Int.add_assoc f' s g'] at h1
  rw [Int.add_assoc (f' + s) g' t] at h1
  exact h1

theorem centering_linear_cross_identity (x d y : Int) :
    (x - y) = (x - d - y) + d := by
  rw [Int.sub_eq_add_neg (a := x - d) (b := y), Int.sub_eq_add_neg (a := x) (b := d)]
  rw [Int.add_assoc (x + -d) (-y) d, Int.add_comm (-y) d]
  rw [← Int.add_assoc (x + -d) d (-y), Int.add_assoc x (-d) d, Int.add_left_neg, Int.add_zero]
  rw [← Int.sub_eq_add_neg (a := x) (b := y)]

theorem centering_sq_expansion (xp d y : Int) :
    (xp + d - y) * (xp + d - y) =
      (xp - y) * (xp - y) + (2 * (xp * d) + d * d) + (-2 * (y * d)) := by
  have hre : xp + d - y = (xp - y) + d := by
    rw [Int.sub_eq_add_neg (a := xp + d) (b := y), Int.add_assoc xp d (-y), Int.add_comm d (-y)]
    rw [← Int.add_assoc xp (-y) d, ← Int.sub_eq_add_neg (a := xp) (b := y)]
  rw [hre, Int.add_mul (xp - y) d ((xp - y) + d)]
  rw [Int.mul_add (xp - y) (xp - y) d, Int.mul_add d (xp - y) d]
  rw [Int.mul_comm d (xp - y), Int.add_assoc ((xp - y) * (xp - y)) ((xp - y) * d) ((xp - y) * d + d * d)]
  rw [← Int.add_assoc ((xp - y) * d) ((xp - y) * d) (d * d), ← Int.two_mul ((xp - y) * d)]
  rw [Int.sub_mul xp y d, Int.mul_sub 2 (xp * d) (y * d)]
  rw [Int.sub_eq_add_neg (a := 2 * (xp * d)) (b := 2 * (y * d))]
  rw [← Int.neg_mul 2 (y * d)]
  rw [Int.add_assoc (2 * (xp * d)) (-2 * (y * d)) (d * d), Int.add_comm (-2 * (y * d)) (d * d)]
  rw [← Int.add_assoc (2 * (xp * d)) (d * d) (-2 * (y * d))]
  rw [← Int.add_assoc ((xp - y) * (xp - y)) (2 * (xp * d) + d * d) (-2 * (y * d))]

theorem box_pruning_monotone {g gb dist f : Int} (hg : g <= gb) :
    boxLowerBound dist f gb <= reducedCost dist f g := by
  dsimp [boxLowerBound, reducedCost]
  rw [Int.sub_eq_add_neg (a := dist - f) (b := gb), Int.sub_eq_add_neg (a := dist - f) (b := g)]
  exact Int.add_le_add_left (Int.neg_le_neg hg) (dist - f)

theorem spanning_tree_edge_count {n m : Nat} (hn : 1 <= n) (_hm : 1 <= m) :
    (n + m - 1) + 1 = n + m := by
  have h1 : 1 <= n + m := Nat.le_trans hn (Nat.le_add_right n m)
  exact Nat.sub_add_cancel h1

theorem spanning_tree_memory_linear {n m : Nat} (hn : 1 <= n) (_hm : 1 <= m) :
    n + m - 1 < n + m := by
  have h1 : 1 <= n + m := Nat.le_trans hn (Nat.le_add_right n m)
  exact Nat.sub_lt h1 (by decide : 0 < 1)

theorem transport_marginal_sum_eq (p1 p2 a : Int) (h : p1 + p2 = a) :
    p2 + p1 = a := by
  rw [Int.add_comm p2 p1]
  exact h

theorem mass_balance_nonneg {a b : Int} (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem box_dist_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem coarse_lift_marginal_preserve (p1 p2 pbar : Int) (h : p1 + p2 = pbar) :
    pbar - p1 = p2 := by
  rw [← h, Int.add_comm p1 p2, Int.add_sub_cancel]

theorem primal_dual_gap_nonneg {primal dual : Int} (h : dual <= primal) :
    0 <= primal - dual := Int.sub_nonneg.mpr h

theorem shiftedSq_symm (x d y : Int) :
    shiftedSq x d y = shiftedSq (x - d) 0 y := by
  dsimp [shiftedSq]
  rw [Int.sub_zero]

theorem pivot_cycle_parity_cancel (theta : Int) :
    theta + (-theta) = 0 := Int.add_right_neg theta

theorem pivot_flow_update_nonneg {p theta : Int} (h : theta <= p) :
    0 <= p - theta := Int.sub_nonneg.mpr h

theorem box_dual_max_dominates {g gb : Int} (h : g <= gb) :
    -gb <= -g := Int.neg_le_neg h

theorem optimal_ot_symmetric_cost (x y : Int) :
    (x - y) * (x - y) = (y - x) * (y - x) := by
  have hn : y - x = -(x - y) := by rw [Int.neg_sub]
  rw [hn, Int.neg_mul_neg]

end DeblaisNetworkSimplexOt
