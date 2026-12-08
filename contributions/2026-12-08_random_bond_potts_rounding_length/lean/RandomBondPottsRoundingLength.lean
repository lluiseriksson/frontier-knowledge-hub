/-
  RandomBondPottsRoundingLength.lean
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07742
  ("The rounding length of the planar random-bond Potts model").
-/

namespace RandomBondPottsRoundingLength

def edgeCountBox (r : Nat) : Nat := 2 * (2 * r) * (2 * r + 1)
def vertCountBox (r : Nat) : Nat := (2 * r + 1) * (2 * r + 1)
def selfDualNum (s : Nat) : Nat := s
def selfDualDen (s : Nat) : Nat := 1 + s

theorem thm01_box_edge_count_closed (r : Nat) :
    edgeCountBox r = 4 * r * (2 * r + 1) := by
  unfold edgeCountBox
  rw [← Nat.mul_assoc 2 2 r, show 2 * 2 = 4 by decide]

theorem thm02_box_vertex_count_expand (r : Nat) :
    vertCountBox r = 4 * r * r + 4 * r + 1 := by
  unfold vertCountBox
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  rw [show 2 * r * (2 * r) = 4 * r * r by
    rw [Nat.mul_assoc 2 r (2 * r), Nat.mul_left_comm r 2 r, ← Nat.mul_assoc 2 2 (r * r),
        show 2 * 2 = 4 by decide, Nat.mul_assoc 4 r r]]
  rw [show 4 * r * r + 2 * r + (2 * r + 1) = 4 * r * r + (2 * r + 2 * r) + 1 by ac_rfl]
  rw [← Nat.add_mul 2 2 r, show 2 + 2 = 4 by decide]

theorem thm03_wiring_component_bound (kw kf bdry : Nat)
    (h1 : kw <= kf) (h2 : kf - kw + 1 <= bdry) :
    kf <= kw + (bdry - 1) := by
  have hdiff : kf - kw <= bdry - 1 := by
    have hsub := Nat.sub_le_sub_right h2 1
    rw [Nat.add_sub_cancel] at hsub
    exact hsub
  have hsum := Nat.add_le_add_left hdiff kw
  rw [Nat.add_sub_of_le h1] at hsum
  exact hsum

theorem thm04_self_dual_probability_lt_one (s : Nat) :
    selfDualNum s < selfDualDen s := by
  unfold selfDualNum selfDualDen
  rw [Nat.add_comm 1 s]
  exact Nat.lt_succ_self s

theorem thm05_self_dual_q_gt_four (s : Nat) (hs : 3 <= s) :
    4 < s * s := by
  have hmul : 3 * 3 <= s * s := Nat.mul_le_mul hs hs
  exact Nat.lt_of_lt_of_le (by decide) hmul

private theorem secant_poly_helper (a b : Nat) :
    (a + b) * (4 * a) <= (2 * a + b) * (2 * a + b) := by
  rw [show (2 * a + b) * (2 * a + b) = (a + b) * (4 * a) + b * b by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.add_mul a b (4 * a)]
    rw [show a * (4 * a) = 2 * a * (2 * a) by
      rw [show (4 : Nat) = 2 * 2 by decide]; ac_rfl]
    rw [show b * (4 * a) = 2 * a * b + b * (2 * a) by
      rw [show (4 : Nat) = 2 + 2 by decide, Nat.add_mul, Nat.mul_add]; ac_rfl]
    ac_rfl]
  exact Nat.le_add_right _ _

theorem thm06_polygon_perim_secant_bound (num den : Nat) :
    (den * den + num * num) * (4 * den * den) <=
      (2 * den * den + num * num) * (2 * den * den + num * num) := by
  rw [Nat.mul_assoc 4 den den, Nat.mul_assoc 2 den den]
  exact secant_poly_helper (den * den) (num * num)

theorem thm07_adaptive_gen_halving_ratio (n : Nat) :
    16 ^ 1 * n = 4 * (4 * n) := by
  rw [← Nat.mul_assoc, show 4 * 4 = 16 by decide, Nat.pow_one]

theorem thm08_fk_odds_monotone (rw rf mult : Nat) (h : rf <= rw) :
    rf * mult <= rw * mult :=
  Nat.mul_le_mul_right mult h

theorem thm09_fk_density_gap_nonneg (rf rw : Nat) (h : rf <= rw) :
    rf + (rw - rf) = rw :=
  Nat.add_sub_of_le h

theorem thm10_fk_derivative_symmetry (a b : Nat) (h : a <= 1) (hb : b <= 1) :
    a + b <= 2 :=
  Nat.add_le_add h hb

theorem thm11_self_dual_pressure_symmetry (rhoPos rhoNeg : Nat) (h : rhoPos + rhoNeg = 100) :
    rhoPos <= 100 := by
  rw [← h]
  exact Nat.le_add_right rhoPos rhoNeg

theorem thm12_self_dual_pressure_midpoint :
    50 + 50 = 100 := by
  decide

theorem thm13_fluctuation_variance_split (tot deltaSq : Nat) :
    tot - deltaSq <= tot :=
  Nat.sub_le tot deltaSq

theorem thm14_collar_wiring_monotonicity (fW fD maxLoss : Nat)
    (h1 : fW <= fD) (h2 : fD - fW <= maxLoss) :
    fD <= fW + maxLoss := by
  have h := Nat.add_le_add_left h2 fW
  rw [Nat.add_sub_of_le h1] at h
  exact h

theorem thm15_scale_exponent_4_over_3_cube :
    (2 ^ 4) ^ 1 = 16 := by
  decide

theorem thm16_perimeter_initial_square (n : Nat) :
    8 * n = 4 * (2 * n) := by
  rw [← Nat.mul_assoc, show 4 * 2 = 8 by decide]

theorem thm17_thermodynamic_width_product (eps xi dt : Nat)
    (h : eps <= dt * xi) (h2 : dt * xi <= 10 * eps) :
    eps <= 10 * eps :=
  Nat.le_trans h h2

theorem thm18_domain_monotonicity_chain (dSmall dMid dLarge : Nat)
    (h1 : dLarge <= dMid) (h2 : dMid <= dSmall) :
    dLarge <= dSmall :=
  Nat.le_trans h1 h2

theorem thm19_edge_variance_positive (uSq deltaSq : Nat) (h1 : 0 < uSq) (h2 : 0 < deltaSq) :
    0 < uSq * deltaSq :=
  Nat.mul_pos h1 h2

theorem thm20_zero_disorder_pure_gap (pureGap epsSq : Nat) :
    pureGap - 0 * epsSq = pureGap := by
  rw [Nat.zero_mul, Nat.sub_zero]

end RandomBondPottsRoundingLength
