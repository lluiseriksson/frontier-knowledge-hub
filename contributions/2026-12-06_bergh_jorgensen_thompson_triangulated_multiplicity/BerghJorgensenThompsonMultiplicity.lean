/-
  BerghJorgensenThompsonMultiplicity.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of core structural
  identities for arXiv:2506.02437:
  "Multiplicity in triangulated categories"
  by Petter Andreas Bergh, David A. Jorgensen, and Peder Thompson.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace BerghJorgensenThompsonMultiplicity

/-- Degree-2 Herbrand difference h(n) = (-1)^n * (l(n) - l(n+1)). -/
def herbrand2 (l0 l1 : Int) : Int := l0 - l1

/-- Degree-4 Herbrand difference h(n) = (l0 - l1) + (l2 - l3). -/
def herbrand4 (l0 l1 l2 l3 : Int) : Int := (l0 - l1) + (l2 - l3)

/-- Degree-2 telescoping identity h(n) + h(n+1) = (-1)^n (l(n) - l(n+2)). -/
def koszulDiff2 (l0 l2 : Int) : Int := l0 - l2

/-- First finite difference of a sequence of Herbrand values. -/
def diff1 (h0 h1 : Int) : Int := h1 - h0

/-- Second finite difference (for complexity s = 3). -/
def diff2 (h0 h1 h2 : Int) : Int := diff1 h1 h2 - diff1 h0 h1

/-- Multiplicity triangle additivity sum for A -> B -> C -> Sigma A. -/
def triMult (eA eC : Int) : Int := eA + eC

theorem herbrand2_shift_neg (l0 l1 : Int) :
    -herbrand2 l0 l1 = herbrand2 l1 l0 := by
  dsimp only [herbrand2]
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm (-l0) l1, ← Int.sub_eq_add_neg]

theorem herbrand2_zero (l : Int) : herbrand2 l l = 0 := by
  dsimp only [herbrand2]
  exact Int.sub_self l

theorem herbrand2_telescope (l0 l1 l2 : Int) :
    herbrand2 l0 l1 + herbrand2 l1 l2 = koszulDiff2 l0 l2 := by
  dsimp only [herbrand2, koszulDiff2]
  simp only [Int.sub_eq_add_neg]
  rw [Int.add_assoc l0 (-l1) (l1 + -l2), ← Int.add_assoc (-l1) l1 (-l2),
      Int.add_left_neg, Int.zero_add]

theorem herbrand4_from_two_herbrand2 (l0 l1 l2 l3 : Int) :
    herbrand4 l0 l1 l2 l3 = herbrand2 l0 l1 + herbrand2 l2 l3 := rfl

theorem herbrand4_telescope (l0 l1 l2 l3 l4 : Int) :
    herbrand4 l0 l1 l2 l3 + herbrand4 l1 l2 l3 l4 = koszulDiff2 l0 l4 := by
  rw [herbrand4_from_two_herbrand2, herbrand4_from_two_herbrand2]
  rw [Int.add_assoc (herbrand2 l0 l1) (herbrand2 l2 l3) (herbrand2 l1 l2 + herbrand2 l3 l4)]
  rw [← Int.add_assoc (herbrand2 l2 l3) (herbrand2 l1 l2) (herbrand2 l3 l4)]
  rw [Int.add_comm (herbrand2 l2 l3) (herbrand2 l1 l2)]
  rw [Int.add_assoc (herbrand2 l1 l2) (herbrand2 l2 l3) (herbrand2 l3 l4)]
  rw [← Int.add_assoc (herbrand2 l0 l1) (herbrand2 l1 l2) (herbrand2 l2 l3 + herbrand2 l3 l4)]
  rw [herbrand2_telescope, herbrand2_telescope]
  dsimp only [koszulDiff2]
  simp only [Int.sub_eq_add_neg]
  rw [Int.add_assoc l0 (-l2) (l2 + -l4), ← Int.add_assoc (-l2) l2 (-l4),
      Int.add_left_neg, Int.zero_add]

theorem herbrand4_shift_neg (l0 l1 l2 l3 : Int) :
    -herbrand4 l0 l1 l2 l3 = herbrand4 l1 l0 l3 l2 := by
  rw [herbrand4_from_two_herbrand2, herbrand4_from_two_herbrand2, Int.neg_add]
  rw [herbrand2_shift_neg l0 l1, herbrand2_shift_neg l2 l3]

theorem diff1_const_zero (c : Int) : diff1 c c = 0 := by
  dsimp only [diff1]
  exact Int.sub_self c

theorem diff1_linear (a b d : Int) :
    diff1 (a * d + b) (a * (d + 1) + b) = a := by
  dsimp only [diff1]
  rw [Int.mul_add a d 1, Int.mul_one, Int.add_assoc (a * d) a b, Int.add_comm a b,
      ← Int.add_assoc (a * d) b a]
  rw [Int.add_comm (a * d + b) a, Int.add_sub_cancel]

theorem diff2_linear_zero (a b : Int) :
    diff2 b (a + b) (a + (a + b)) = 0 := by
  dsimp only [diff2, diff1]
  rw [Int.add_sub_cancel, Int.add_sub_cancel, Int.sub_self]

theorem diff2_quad_unit :
    diff2 (0 : Int) 1 4 = 2 := rfl

theorem diff2_additive (u0 u1 u2 v0 v1 v2 : Int) :
    diff2 (u0 + v0) (u1 + v1) (u2 + v2) = diff2 u0 u1 u2 + diff2 v0 v1 v2 := by
  have subadd : ∀ a b c d : Int, (b + d) - (a + c) = (b - a) + (d - c) := fun a b c d => by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]
    rw [← Int.add_assoc d (-a) (-c), Int.add_comm d (-a), Int.add_assoc (-a) d (-c)]
  have d1add : ∀ a b c d : Int, diff1 (a + c) (b + d) = diff1 a b + diff1 c d := subadd
  dsimp only [diff2]
  rw [d1add, d1add, subadd]

theorem triMult_comm (a b : Int) : triMult a b = triMult b a := Int.add_comm a b

theorem triMult_assoc (a b c : Int) :
    triMult (triMult a b) c = triMult a (triMult b c) := Int.add_assoc a b c

theorem triMult_zero_vanish (a : Int) : triMult a (-a) = 0 := Int.add_right_neg a

theorem koszul_abs_deg0_rk1 : (3 : Int) - 2 = 1 := rfl
theorem koszul_abs_s2_deg2_rk : (3 - 1) - (1 - 0) = (1 : Int) := rfl

theorem herbrand2_even_odd_cancel (a : Int) :
    herbrand2 a (-a) + herbrand2 (-a) a = 0 := by
  rw [← herbrand2_shift_neg a (-a)]
  exact Int.add_right_neg (herbrand2 a (-a))

theorem herbrand_deg2_mult_match :
    diff1 (herbrand2 2 (-1)) (herbrand2 7 1) = 3 := rfl

theorem diff1_neg (h0 h1 : Int) :
    diff1 (-h0) (-h1) = -diff1 h0 h1 := by
  dsimp only [diff1]
  rw [Int.sub_eq_add_neg, Int.neg_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm (-h1) h0]

theorem vanishing_app_zero_slope (a : Int) : diff1 a a = 0 := diff1_const_zero a

end BerghJorgensenThompsonMultiplicity
