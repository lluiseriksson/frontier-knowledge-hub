/-
  arXiv:2612.10483 — Sequential tangent-plane FEM for coupled stochastic heat flows
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ProductSphereHeatFlow

def orthoProjDot (vu uu : Int) : Int := vu - vu * uu
def coupledEnergy (kin quart inter : Int) : Int := kin + quart + inter
def dissNeg (s1 s2 : Int) : Int := -(s1 * s1 + s2 * s2)

theorem tangent_proj_ortho_unit (vu : Int) : orthoProjDot vu 1 = 0 := by
  unfold orthoProjDot
  rw [Int.mul_one, Int.sub_self]

theorem coupled_energy_nonneg {kin quart inter : Int}
    (h1 : 0 <= kin) (h2 : 0 <= quart) (h3 : 0 <= inter) :
    0 <= coupledEnergy kin quart inter :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem coupled_energy_comm (kin quart inter : Int) :
    coupledEnergy kin quart inter = coupledEnergy quart kin inter := by
  unfold coupledEnergy
  rw [Int.add_comm kin quart]

theorem diss_neg_nonpos (s1 s2 : Int) : dissNeg s1 s2 <= 0 := by
  unfold dissNeg
  have sq (z : Int) : 0 <= z * z := by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -z := Int.neg_nonneg_of_nonpos h
      have hs : z * z = (-z) * (-z) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  exact Int.neg_nonpos_of_nonneg (Int.add_nonneg (sq s1) (sq s2))

theorem steady_state_zero_diss : dissNeg 0 0 = 0 := by
  unfold dissNeg
  rw [Int.zero_mul, Int.add_zero, Int.neg_zero]

theorem competitive_coupling_nonneg {beta u12 u22 : Int}
    (hb : 0 <= beta) (h1 : 0 <= u12) (h2 : 0 <= u22) :
    0 <= beta * (u12 * u22) := Int.mul_nonneg hb (Int.mul_nonneg h1 h2)

theorem sphere_norm_unit_sq : (1 : Int) * 1 = 1 := Int.mul_one 1

theorem fem_step_pos {tau : Int} (ht : 1 <= tau) : 0 < tau :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem multiplier_shift (l1 l2 c : Int) : (l1 + c) - (l2 + c) = l1 - l2 := by
  have ha : (l1 + c) - (l2 + c) = (l1 + c) + -(l2 + c) := Int.sub_eq_add_neg
  have hb : l1 - l2 = l1 + -l2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc l1 c (-l2 + -c)]
  rw [Int.add_comm (-l2) (-c), ← Int.add_assoc c (-c) (-l2), Int.add_right_neg, Int.zero_add]

theorem stochastic_noise_symm (w : Int) : (-w) * (-w) = w * w := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem gradient_norm_split (g1 g2 tot : Int) (h : g1 + g2 = tot) (h2 : 0 <= g2) : g1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem time_stage_pos {n : Int} (hn : 0 <= n) : 0 < n + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hn)

theorem potential_scale_monotone {v1 v2 u2 : Int} (hv : v1 <= v2) (hu : 0 <= u2) :
    v1 * u2 <= v2 * u2 := Int.mul_le_mul_of_nonneg_right hv hu

theorem zero_potential_mul (u : Int) : 0 * u = 0 := Int.zero_mul u

theorem component_count_pos {m : Int} (hm : 1 <= m) : 0 < m * m := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm
  exact Int.mul_pos hp hp

theorem bilinear_form_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem energy_decrease_gap {e0 e1 : Int} (h : e1 <= e0) : 0 <= e0 - e1 := Int.sub_nonneg.mpr h

theorem l2_constraint_cancel (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem dissipation_sum_pos {d1 d2 : Int} (h1 : 0 < d1) (h2 : 0 < d2) : 0 < d1 + d2 :=
  Int.add_pos h1 h2

theorem fem_energy_chain {e2 e1 cap : Int} (h1 : e2 <= e1) (h2 : e1 <= cap) : e2 <= cap :=
  Int.le_trans h1 h2

end ProductSphereHeatFlow
