/-
  arXiv:2612.10715 — Create, Duplicate, or Be Eaten: Random-Walk Learning vs. Pac-Man Attack
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace RandomWalkStalenessComm

def staleness (t a : Int) : Int := t - a
def commCost (m z : Int) : Int := m * z

theorem staleness_nonneg {t a : Int} (h : a <= t) : 0 <= staleness t a :=
  Int.sub_nonneg.mpr h

theorem staleness_zero_fresh (t : Int) : staleness t t = 0 := Int.sub_self t

theorem staleness_unit_step (t a : Int) : staleness (t + 1) a = staleness t a + 1 := by
  unfold staleness
  have h1 : (t + 1) - a = (t + 1) + -a := Int.sub_eq_add_neg
  have h2 : t - a = t + -a := Int.sub_eq_add_neg
  rw [h1, h2, Int.add_assoc t 1 (-a), Int.add_comm 1 (-a), ← Int.add_assoc t (-a) 1]

theorem staleness_monotone_t {t1 t2 a : Int} (ht : t1 <= t2) :
    staleness t1 a <= staleness t2 a := by
  unfold staleness
  have h1 : t1 - a = t1 + -a := Int.sub_eq_add_neg
  have h2 : t2 - a = t2 + -a := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_right ht (-a)

theorem staleness_antitone_a {t a1 a2 : Int} (ha : a1 <= a2) :
    staleness t a2 <= staleness t a1 := by
  unfold staleness
  have h1 : t - a2 = t + -a2 := Int.sub_eq_add_neg
  have h2 : t - a1 = t + -a1 := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_left (Int.neg_le_neg ha) t

theorem staleness_upper_bound {t a : Int} (ha : 0 <= a) :
    staleness t a <= t := by
  unfold staleness
  have hs : t - a = t + -a := Int.sub_eq_add_neg
  rw [hs]
  have hn := Int.add_le_add_left (Int.neg_nonpos_of_nonneg ha) t
  rw [Int.add_zero] at hn
  exact hn

theorem comm_cost_add (m z1 z2 : Int) :
    commCost m (z1 + z2) = commCost m z1 + commCost m z2 :=
  Int.mul_add m z1 z2

theorem comm_cost_zero (m : Int) : commCost m 0 = 0 := Int.mul_zero m

theorem comm_cost_nonneg {m z : Int} (hm : 0 <= m) (hz : 0 <= z) :
    0 <= commCost m z := Int.mul_nonneg hm hz

theorem comm_cost_monotone_z {m z1 z2 : Int} (hm : 0 <= m) (hz : z1 <= z2) :
    commCost m z1 <= commCost m z2 :=
  Int.mul_le_mul_of_nonneg_left hz hm

theorem comm_cost_duplication_double (m z : Int) :
    commCost m (2 * z) = 2 * commCost m z := by
  unfold commCost
  rw [← Int.mul_assoc, Int.mul_comm m 2, Int.mul_assoc]

theorem comm_cumul_telescoping (m s z : Int) :
    (commCost m s + commCost m z) - commCost m s = commCost m z := by
  rw [Int.add_comm (commCost m s) (commCost m z), Int.add_sub_cancel]

theorem rw_sgd_step_gap (x g eta : Int) : x - (x - eta * g) = eta * g := by
  have h1 : x - eta * g = x + -(eta * g) := Int.sub_eq_add_neg
  have h2 : x - (x + -(eta * g)) = x + -(x + -(eta * g)) := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.neg_neg]
  rw [← Int.add_assoc x (-x) (eta * g), Int.add_right_neg, Int.zero_add]

theorem rw_sgd_step_descent {x g eta : Int} (h : 0 < eta * g) :
    x - eta * g < x := by
  have h1 := Int.add_lt_add_left h (x - eta * g)
  rw [Int.add_zero] at h1
  have hcan : (x - eta * g) + eta * g = x := by
    have hs : x - eta * g = x + -(eta * g) := Int.sub_eq_add_neg
    rw [hs, Int.add_assoc x (-(eta * g)) (eta * g), Int.add_left_neg, Int.add_zero]
  rw [hcan] at h1
  exact h1

theorem stationary_convex_upper {p1 p2 g1 g2 gmax : Int}
    (hp1 : 0 <= p1) (hp2 : 0 <= p2) (h1 : g1 <= gmax) (h2 : g2 <= gmax) (hsum : p1 + p2 = 1) :
    p1 * g1 + p2 * g2 <= gmax := by
  have hm := Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hp1) (Int.mul_le_mul_of_nonneg_left h2 hp2)
  rw [← Int.add_mul, hsum, Int.one_mul] at hm
  exact hm

theorem stationary_convex_lower {p1 p2 g1 g2 gmin : Int}
    (hp1 : 0 <= p1) (hp2 : 0 <= p2) (h1 : gmin <= g1) (h2 : gmin <= g2) (hsum : p1 + p2 = 1) :
    gmin <= p1 * g1 + p2 * g2 := by
  have hm := Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hp1) (Int.mul_le_mul_of_nonneg_left h2 hp2)
  rw [← Int.add_mul, hsum, Int.one_mul] at hm
  exact hm

theorem batch_staleness_avg_bound {s1 s2 u : Int} (h1 : s1 <= u) (h2 : s2 <= u) :
    s1 + s2 <= 2 * u := by
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]
  exact Int.add_le_add h1 h2

theorem attack_drop_budget {alive eaten total : Int} (h : alive + eaten = total) (he : 0 <= eaten) :
    alive <= total := by
  rw [← h]
  exact Int.le_add_of_nonneg_right he

theorem dup_rate_pos {n k : Int} (hn : 0 <= n) (hk : 0 < k) : 0 < n + k := by
  have h1 := Int.add_lt_add_left hk n
  rw [Int.add_zero] at h1
  exact Int.lt_of_le_of_lt hn h1

theorem staleness_comm_chain {t a c : Int} (h1 : staleness t a <= c) (h2 : a <= t) :
    0 <= c := Int.le_trans (Int.sub_nonneg.mpr h2) h1

end RandomWalkStalenessComm
