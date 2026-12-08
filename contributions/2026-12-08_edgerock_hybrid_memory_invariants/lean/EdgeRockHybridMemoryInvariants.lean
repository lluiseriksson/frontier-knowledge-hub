namespace EdgeRockHybridMemoryInvariants

/-- Two-dimensional squared norm `x^2 + y^2`. -/
def vecNormSq2 (x y : Int) : Int := x * x + y * y

/-- Orthogonal rotation image norm preserve: `(c*x - s*y)^2 + (s*x + c*y)^2`. -/
def rotNormSq2 (c s x y : Int) : Int :=
  (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y)

/-- Relative sequence position gap `posT - posS`. -/
def relPosGap (posT posS : Int) : Int := posT - posS

theorem vecNormSq2_nonneg (x y : Int) : 0 <= vecNormSq2 x y := by
  dsimp [vecNormSq2]
  have s1 : 0 <= x * x := by
    cases Int.le_total 0 x with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -x := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  have s2 : 0 <= y * y := by
    cases Int.le_total 0 y with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -y := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg s1 s2

theorem rotNormSq2_identity (c s x y : Int) :
    rotNormSq2 c s x y = (c * c + s * s) * (x * x + y * y) := by
  dsimp [rotNormSq2]
  have hsub : ∀ a b : Int, (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
    intro a b
    rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
    rw [Int.sub_eq_add_neg (a := a * a - a * b) (b := a * b - b * b)]
    rw [Int.sub_eq_add_neg (a := a * b) (b := b * b), Int.neg_add (a := a * b) (b := -(b * b)), Int.neg_neg]
    rw [Int.sub_eq_add_neg (a := a * a) (b := a * b)]
    rw [← Int.add_assoc (a * a + -(a * b)) (-(a * b)) (b * b), Int.add_assoc (a * a) (-(a * b)) (-(a * b))]
    have h2 : -(a * b) + -(a * b) = -(2 * (a * b)) := by
      rw [← Int.neg_add (a := a * b) (b := a * b), ← Int.two_mul (a * b)]
    rw [h2, Int.add_assoc (a * a) (-(2 * (a * b))) (b * b)]
    rw [Int.add_comm (-(2 * (a * b))) (b * b), ← Int.add_assoc (a * a) (b * b) (-(2 * (a * b)))]
    rw [← Int.sub_eq_add_neg (a := a * a + b * b) (b := 2 * (a * b))]
  have hadd : ∀ u v : Int, (u + v) * (u + v) = (u * u + v * v) + 2 * (u * v) := by
    intro u v
    rw [Int.add_mul u v (u + v), Int.mul_add u u v, Int.mul_add v u v, Int.mul_comm v u]
    rw [Int.add_assoc (u * u) (u * v) (u * v + v * v), ← Int.add_assoc (u * v) (u * v) (v * v)]
    rw [← Int.two_mul (u * v)]
    rw [Int.add_comm (2 * (u * v)) (v * v), ← Int.add_assoc (u * u) (v * v) (2 * (u * v))]
  have hcross : 2 * (c * x * (s * y)) = 2 * (s * x * (c * y)) := by
    have hxy : c * x * (s * y) = s * x * (c * y) := by
      rw [Int.mul_assoc c x (s * y), Int.mul_comm x (s * y)]
      rw [Int.mul_assoc s y x, Int.mul_comm y x, ← Int.mul_assoc s x y]
      rw [Int.mul_comm c (s * x * y), Int.mul_assoc (s * x) y c, Int.mul_comm y c]
    rw [hxy]
  rw [hsub (c * x) (s * y), hadd (s * x) (c * y), hcross]
  rw [Int.sub_eq_add_neg (a := c * x * (c * x) + s * y * (s * y)) (b := 2 * (s * x * (c * y)))]
  rw [Int.add_assoc (c * x * (c * x) + s * y * (s * y)) (-(2 * (s * x * (c * y)))) (s * x * (s * x) + c * y * (c * y) + 2 * (s * x * (c * y)))]
  rw [Int.add_comm (-(2 * (s * x * (c * y)))) (s * x * (s * x) + c * y * (c * y) + 2 * (s * x * (c * y)))]
  rw [Int.add_assoc (s * x * (s * x) + c * y * (c * y)) (2 * (s * x * (c * y))) (-(2 * (s * x * (c * y))))]
  rw [Int.add_right_neg, Int.add_zero]
  have hsq : ∀ p q : Int, (p * q) * (p * q) = (p * p) * (q * q) := by
    intro p q
    rw [Int.mul_assoc p q (p * q), Int.mul_comm q (p * q)]
    rw [Int.mul_assoc p q q, ← Int.mul_assoc p p (q * q)]
  rw [hsq c x, hsq s y, hsq s x, hsq c y]
  rw [Int.add_assoc (c * c * (x * x)) (s * s * (y * y)) (s * s * (x * x) + c * c * (y * y))]
  rw [Int.add_comm (s * s * (y * y)) (s * s * (x * x) + c * c * (y * y))]
  rw [Int.add_assoc (s * s * (x * x)) (c * c * (y * y)) (s * s * (y * y))]
  rw [Int.add_comm (c * c * (y * y)) (s * s * (y * y))]
  rw [← Int.add_assoc (c * c * (x * x)) (s * s * (x * x)) (s * s * (y * y) + c * c * (y * y))]
  rw [← Int.add_mul (c * c) (s * s) (x * x)]
  rw [Int.add_comm (s * s * (y * y)) (c * c * (y * y)), ← Int.add_mul (c * c) (s * s) (y * y)]
  rw [← Int.mul_add (c * c + s * s) (x * x) (y * y)]

theorem rotNormSq2_nonneg (c s x y : Int) : 0 <= rotNormSq2 c s x y := by
  dsimp [rotNormSq2]
  exact vecNormSq2_nonneg (c * x - s * y) (s * x + c * y)

theorem relPosGap_shift (posT posS off : Int) :
    relPosGap (posT + off) (posS + off) = relPosGap posT posS := by
  dsimp [relPosGap]
  rw [Int.sub_eq_add_neg (a := posT + off) (b := posS + off), Int.neg_add (a := posS) (b := off)]
  rw [Int.add_assoc posT off (-posS + -off), Int.add_comm (-posS) (-off)]
  rw [← Int.add_assoc off (-off) (-posS), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := posT) (b := posS)]

theorem relPosGap_antisymm (a b : Int) : relPosGap a b = -(relPosGap b a) := by
  dsimp [relPosGap]
  rw [Int.neg_sub]

theorem relPosGap_self_zero (p : Int) : relPosGap p p = 0 := by
  dsimp [relPosGap]
  exact Int.sub_self p

theorem hybrid_block_count_exact : (8 : Nat) * (3 + 1) = 32 := rfl

theorem topk_prefix_thresh_monotone {t1 t2 : Int} (h : t1 <= t2) :
    0 <= t2 - t1 := Int.sub_nonneg.mpr h

theorem immutable_bank_cap_le {used cap : Nat} (h : used <= cap) :
    used + (cap - used) = cap := Nat.add_sub_of_le h

theorem swa_window_cap_pos : (0 : Nat) < 1024 := by decide

theorem rma_slot_null_mass_nonneg {m : Int} (h : 0 <= m) : 0 <= m + 0 := by
  rw [Int.add_zero]
  exact h

theorem state_footprint_double_bytes (nSlots : Nat) : 2 * nSlots = nSlots + nSlots :=
  Nat.two_mul nSlots

theorem transactional_commit_step_pos (seqLen : Nat) : seqLen < seqLen + 1 :=
  Nat.lt_succ_self seqLen

theorem silu_gate_pair_symm (g u : Int) : g * u = u * g := Int.mul_comm g u

theorem rms_norm_scale_square (r x : Int) : (r * x) * (r * x) = r * r * (x * x) := by
  rw [Int.mul_assoc r x (r * x), Int.mul_comm x (r * x)]
  rw [Int.mul_assoc r x x, ← Int.mul_assoc r r (x * x)]

theorem topk_merge_card_bound (k a b : Nat) : Nat.min k (a + b) <= k :=
  Nat.min_le_left k (a + b)

theorem merge_set_size_le_sum (k a b : Nat) : Nat.min k (a + b) <= a + b :=
  Nat.min_le_right k (a + b)

theorem diagnostic_probe_diff_self (v : Int) : v - v = 0 := Int.sub_self v

theorem rope_det_unit_square : (1 : Int) * 1 = 1 := rfl

theorem memory_horizon_add_assoc (a b c : Nat) : a + b + c = a + (b + c) :=
  Nat.add_assoc a b c

end EdgeRockHybridMemoryInvariants
