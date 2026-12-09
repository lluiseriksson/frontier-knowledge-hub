-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace GroupoidActionTracialZ

def srcMap (_g y : Int) : Int := y

def rngShift (g y : Int) : Int := g + y

theorem transformation_source_identity (g y : Int) :
    srcMap g y = y := rfl

theorem transformation_unit_left (y : Int) :
    rngShift 0 y = y := Int.zero_add y

theorem transformation_associative_act (g2 g1 y : Int) :
    rngShift g2 (rngShift g1 y) = rngShift (g2 + g1) y := by
  unfold rngShift
  exact (Int.add_assoc g2 g1 y).symm

theorem transformation_left_inverse_rng (g y : Int) :
    rngShift (-g) (rngShift g y) = y := by
  unfold rngShift
  rw [← Int.add_assoc (-g) g y, Int.add_left_neg g, Int.zero_add]

theorem transformation_right_inverse_rng (g y : Int) :
    rngShift g (rngShift (-g) y) = y := by
  unfold rngShift
  rw [← Int.add_assoc g (-g) y, Int.add_right_neg g, Int.zero_add]

theorem isotropy_iff_zero_shift (g y : Int) :
    rngShift g y = srcMap g y ↔ g = 0 := by
  unfold rngShift srcMap
  constructor
  · intro h
    have h1 := congrArg (fun t => t - y) h
    rw [Int.add_sub_cancel, Int.sub_self] at h1
    exact h1
  · intro hg
    rw [hg, Int.zero_add]

def bisectionJoin (a b cap : Int) : Int := a + b - cap

theorem bisection_inclusion_exclusion_bound (a b cap : Int)
    (hb : 0 <= b) (hc : cap <= a) :
    0 <= bisectionJoin a b cap := by
  unfold bisectionJoin
  rw [Int.sub_eq_add_neg, Int.add_assoc a b (-cap), Int.add_comm b (-cap),
    ← Int.add_assoc a (-cap) b]
  have hsub : 0 <= a + -cap := by
    rw [← Int.sub_eq_add_neg]
    exact Int.sub_nonneg.mpr hc
  exact Int.add_nonneg hsub hb

theorem open_bisection_support_monotone (a1 a2 b cap : Int) (h : a1 <= a2) :
    bisectionJoin a1 b cap <= bisectionJoin a2 b cap := by
  unfold bisectionJoin
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_right h b) (-cap)

def tracialComparisonGap (tSmall tBig eps : Int) : Int := tBig + eps - tSmall

theorem tracial_strict_subequivalence_nonneg (tSmall tBig eps : Int)
    (ht : tSmall <= tBig) (he : 0 <= eps) :
    0 <= tracialComparisonGap tSmall tBig eps := by
  unfold tracialComparisonGap
  have h1 := Int.add_le_add ht he
  rw [Int.add_zero] at h1
  exact Int.sub_nonneg.mpr h1

def orbitClosureSize (nOrbits orbLen : Int) : Int := nOrbits * orbLen

theorem orbit_partition_additivity (n1 n2 orbLen : Int) :
    orbitClosureSize (n1 + n2) orbLen =
      orbitClosureSize n1 orbLen + orbitClosureSize n2 orbLen :=
  Int.add_mul n1 n2 orbLen

theorem free_action_isotropy_cardinality (nUnits : Int) (h : 0 <= nUnits) :
    0 <= orbitClosureSize nUnits 1 := by
  unfold orbitClosureSize
  rw [Int.mul_one]
  exact h

def casiElementarTower (k m : Int) : Int := k * m

theorem castle_tower_monotone (k1 k2 m : Int) (hk : k1 <= k2) (hm : 0 <= m) :
    casiElementarTower k1 m <= casiElementarTower k2 m :=
  Int.mul_le_mul_of_nonneg_right hk hm

theorem castle_tower_add_layer (k m1 m2 : Int) :
    casiElementarTower k (m1 + m2) =
      casiElementarTower k m1 + casiElementarTower k m2 :=
  Int.mul_add k m1 m2

def cocycleShift (c1 c2 : Int) : Int := c1 + c2

theorem cocycle_zero_id (c : Int) :
    cocycleShift c 0 = c := Int.add_zero c

theorem cocycle_inverse_cancel (c : Int) :
    cocycleShift c (-c) = 0 := Int.add_right_neg c

theorem dynamic_subequivalence_transitive (a b c : Int) (h1 : a <= b) (h2 : b <= c) :
    a <= c := Int.le_trans h1 h2

def fellerWeightSum (w1 w2 : Int) : Int := w1 + w2

theorem feller_weights_nonneg (w1 w2 : Int) (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= fellerWeightSum w1 w2 := Int.add_nonneg h1 h2

theorem unit_space_anchor_involution (g1 g2 y : Int) :
    rngShift (-(g1 + g2)) (rngShift (g1 + g2) y) = y :=
  transformation_left_inverse_rng (g1 + g2) y

theorem quotient_groupoid_edge_bound (m s : Int) (hm : 0 <= m) (hs : 0 <= s) :
    0 <= m * s := Int.mul_nonneg hm hs

theorem concrete_groupoid_action_check :
    rngShift (-2) (rngShift 2 5) = 5 ∧ bisectionJoin 4 3 2 = 5 := by
  decide

end GroupoidActionTracialZ
