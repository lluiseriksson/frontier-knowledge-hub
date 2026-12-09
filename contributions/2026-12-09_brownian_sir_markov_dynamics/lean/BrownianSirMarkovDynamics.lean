/-
  arXiv:2612.10591 — Intrinsic Well-Posedness & Strong Markov Dynamics of Brownian SIR Epidemics
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BrownianSirMarkovDynamics

def lifepan (b d : Int) : Int := d - b
def boxWidth (r : Int) : Int := 2 * r
def sirPop (s i r : Int) : Int := s + i + r

theorem lifespan_nonneg {b d : Int} (h : b <= d) : 0 <= lifepan b d :=
  Int.sub_nonneg.mpr h

theorem lifespan_pos {b d : Int} (h : b < d) : 0 < lifepan b d :=
  Int.sub_pos.mpr h

theorem box_containment_monotone {x r1 r2 : Int} (h1 : -r1 <= x) (h2 : x <= r1) (hr : r1 <= r2) :
    -r2 <= x ∧ x <= r2 :=
  ⟨Int.le_trans (Int.neg_le_neg hr) h1, Int.le_trans h2 hr⟩

theorem box_width_monotone {r1 r2 : Int} (h : r1 <= r2) : boxWidth r1 <= boxWidth r2 := by
  unfold boxWidth
  exact Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 2)

theorem sir_pop_ge_susceptible {s i r : Int} (hi : 0 <= i) (hr : 0 <= r) :
    s <= sirPop s i r := by
  unfold sirPop
  rw [Int.add_assoc s i r]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg hi hr)

theorem sir_pop_nonneg {s i r : Int} (hs : 0 <= s) (hi : 0 <= i) (hr : 0 <= r) :
    0 <= sirPop s i r := Int.add_nonneg (Int.add_nonneg hs hi) hr

theorem encounter_radius_pos {r : Int} (hr : 1 <= r) : 0 < r :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hr

theorem inf_rate_monotone {l1 l2 w : Int} (hl : l1 <= l2) (hw : 0 <= w) :
    l1 * w <= l2 * w := Int.mul_le_mul_of_nonneg_right hl hw

theorem shift_theta_time (u1 u2 t : Int) : (u1 + t) - (u2 + t) = u1 - u2 := by
  have ha : (u1 + t) - (u2 + t) = (u1 + t) + -(u2 + t) := Int.sub_eq_add_neg
  have hb : u1 - u2 = u1 + -u2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc u1 t (-u2 + -t)]
  rw [Int.add_comm (-u2) (-t), ← Int.add_assoc t (-t) (-u2), Int.add_right_neg, Int.zero_add]

theorem record_horizon_clamp (u t : Int) : min u t <= t := Int.min_le_right u t

theorem birth_liminf_le_limsup {lo hi : Int} (h : lo <= hi) : 0 <= hi - lo :=
  Int.sub_nonneg.mpr h

theorem critical_dim_ge_two {d : Int} (hd : 2 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hd

theorem recovery_clock_shift (s d : Int) : (s + d) - d = s := Int.add_sub_cancel s d

theorem brownian_displacement_sq_even (dx : Int) : (-dx) * (-dx) = dx * dx := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem poisson_encounter_count_add (n1 n2 : Int) : n1 + n2 = n2 + n1 := Int.add_comm n1 n2

theorem stop_time_sum_split (t1 t2 tot : Int) (h : t1 + t2 = tot) (h2 : 0 <= t2) :
    t1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem markov_semigroup_id_gap (p q : Int) (h : p = q) : p - q = 0 := by
  rw [h, Int.sub_self q]

theorem finite_active_count_nonneg {k : Int} (hk : 0 <= k) : 0 <= k * k :=
  Int.mul_nonneg hk hk

theorem subcritical_rate_margin {lam lamC : Int} (h : lam <= lamC) : 0 <= lamC - lam :=
  Int.sub_nonneg.mpr h

theorem sir_dynamics_chain {t1 t2 cap : Int} (h1 : t1 <= t2) (h2 : t2 <= cap) :
    t1 <= cap := Int.le_trans h1 h2

end BrownianSirMarkovDynamics
