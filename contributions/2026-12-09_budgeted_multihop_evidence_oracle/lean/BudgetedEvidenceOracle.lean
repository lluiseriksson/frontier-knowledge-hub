-- BudgetedEvidenceOracle.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09880

namespace BudgetedEvidenceOracle

def proxyGap (uMax uChosen : Int) : Int := uMax - uChosen

def pascalComb2 (n : Int) : Int := n * (n - 1)

def budgetSlack (b used : Int) : Int := b - used

def convexFloor (w u0 _uj : Int) : Int := w * u0

theorem hockey_m5_k3_sum :
    (1 : Int) + 2 + 3 + 4 = 10 := rfl

theorem comb2_step_exact (n : Int) :
    pascalComb2 (n + 1) - pascalComb2 n = 2 * n := by
  dsimp [pascalComb2]
  have hm : n + 1 - 1 = n := by
    rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [hm]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg, Int.one_mul, Int.mul_one, Int.neg_add, Int.neg_neg]
  have ha : n * n + n + (-(n * n) + n) = (n * n + -(n * n)) + (n + n) := by ac_rfl
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [ha, Int.add_right_neg, Int.zero_add, c2, Int.add_mul, Int.one_mul]

theorem pascalComb2_zero : pascalComb2 0 = 0 := rfl

theorem pascalComb2_one : pascalComb2 1 = 0 := rfl

theorem pascalComb2_nonneg (n : Int) (hn : 1 <= n) :
    0 <= pascalComb2 n := by
  dsimp [pascalComb2]
  exact Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) hn) (Int.sub_nonneg.mpr hn)

theorem pascalComb2_monotone (n1 n2 : Int) (h1 : 1 <= n1) (h12 : n1 <= n2) :
    pascalComb2 n1 <= pascalComb2 n2 := by
  dsimp [pascalComb2]
  have hm1 : 0 <= n1 - 1 := Int.sub_nonneg.mpr h1
  have hn0 : 0 <= n2 := Int.le_trans (by decide : (0 : Int) <= 1) (Int.le_trans h1 h12)
  have hm2 : n1 - 1 <= n2 - 1 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact Int.add_le_add_right h12 (-1)
  exact Int.mul_le_mul h12 hm2 hm1 hn0

theorem proxyGap_nonneg (uMax uChosen : Int) (h : uChosen <= uMax) :
    0 <= proxyGap uMax uChosen :=
  Int.sub_nonneg.mpr h

theorem proxyGap_zero_at_opt (uMax : Int) :
    proxyGap uMax uMax = 0 := by
  dsimp [proxyGap]
  rw [Int.sub_self]

theorem proxyGap_antitone_chosen (uMax u1 u2 : Int) (h : u1 <= u2) :
    proxyGap uMax u2 <= proxyGap uMax u1 := by
  dsimp [proxyGap]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) uMax

theorem proxyGap_monotone_max (u1 u2 uChosen : Int) (h : u1 <= u2) :
    proxyGap u1 uChosen <= proxyGap u2 uChosen := by
  dsimp [proxyGap]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-uChosen)

theorem nested_chain_s_le_g (s p t k g : Int)
    (h1 : s <= p) (h2 : p <= t) (h3 : t <= k) (h4 : k <= g) :
    s <= g :=
  Int.le_trans (Int.le_trans h1 h2) (Int.le_trans h3 h4)

theorem nested_chain_nonneg_gap (s g : Int) (h : s <= g) :
    0 <= g - s :=
  Int.sub_nonneg.mpr h

theorem budgetSlack_nonneg (b used : Int) (h : used <= b) :
    0 <= budgetSlack b used :=
  Int.sub_nonneg.mpr h

theorem budgetSlack_chain (s t b : Int) (hst : s <= t) (_htb : t <= b) :
    budgetSlack b t <= budgetSlack b s := by
  dsimp [budgetSlack]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg hst) b

theorem budgetSlack_tight (b : Int) :
    budgetSlack b b = 0 := by
  dsimp [budgetSlack]
  rw [Int.sub_self]

theorem oracle_floor_monotone (w u0 uj : Int) (hw : 0 <= w) (h : u0 <= uj) :
    convexFloor w u0 uj <= w * uj :=
  Int.mul_le_mul_of_nonneg_left h hw

theorem oracle_weight_pos_sum (w1 w2 : Int) (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= w1 + w2 :=
  Int.add_nonneg h1 h2

theorem cdf_bound_monotone (c1 c2 m : Int) (hc : c1 <= c2) (hm : c2 <= m) :
    c1 <= m :=
  Int.le_trans hc hm

theorem cdf_prod_bound (p1 p2 q1 q2 : Int) (hp0 : 0 <= p1) (hp : p1 <= q1) (hq0 : 0 <= p2) (hq : p2 <= q2) :
    p1 * p2 <= q1 * q2 :=
  Int.mul_le_mul hp hq hq0 (Int.le_trans hp0 hp)

theorem oracle_k2_m5_uniform : (5 : Int) * 1 = 5 := rfl

end BudgetedEvidenceOracle
