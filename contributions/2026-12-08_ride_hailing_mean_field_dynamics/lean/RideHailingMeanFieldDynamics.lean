namespace RideHailingMeanFieldDynamics

/-- Three-hub simplex state total `d0 + d1 + d2`. -/
def simplexTotal (d0 d1 d2 : Int) : Int := d0 + d1 + d2

/-- Filippov tangent drift preserving mass `f0 + f1 + f2 = 0`. -/
def isTangent (f0 f1 f2 : Int) : Prop := f0 + f1 + f2 = 0

/-- Scaled Euler simplex update `q * d + eta * f`. -/
def scaledEuler (q d eta f : Int) : Int := q * d + eta * f

theorem sum3_add_rearrange (a0 b0 a1 b1 a2 b2 : Int) :
    (a0 + b0) + (a1 + b1) + (a2 + b2) = (a0 + a1 + a2) + (b0 + b1 + b2) := by
  have swap2 : forall u v w z : Int, (u + v) + (w + z) = (u + w) + (v + z) := by
    intro u v w z
    rw [Int.add_assoc u v (w + z), ← Int.add_assoc v w z, Int.add_comm v w]
    rw [Int.add_assoc w v z, ← Int.add_assoc u w (v + z)]
  rw [swap2 a0 b0 a1 b1, Int.add_assoc (a0 + a1) (b0 + b1) (a2 + b2)]
  rw [Int.add_comm (b0 + b1) (a2 + b2), Int.add_assoc a2 b2 (b0 + b1)]
  rw [Int.add_comm b2 (b0 + b1), ← Int.add_assoc (a0 + a1) a2 (b0 + b1 + b2)]

theorem simplex_mass_conserved {d0 d1 d2 f0 f1 f2 eta q : Int}
    (hd : simplexTotal d0 d1 d2 = q) (hf : isTangent f0 f1 f2) :
    simplexTotal (scaledEuler q d0 eta f0) (scaledEuler q d1 eta f1) (scaledEuler q d2 eta f2) =
      q * q := by
  dsimp [simplexTotal, scaledEuler, isTangent] at *
  rw [sum3_add_rearrange (q * d0) (eta * f0) (q * d1) (eta * f1) (q * d2) (eta * f2)]
  rw [← Int.mul_add q d0 d1, ← Int.mul_add q (d0 + d1) d2]
  rw [← Int.mul_add eta f0 f1, ← Int.mul_add eta (f0 + f1) f2]
  rw [hd, hf, Int.mul_zero, Int.add_zero]

theorem best_response_vertex_tangent (e0 e1 e2 d0 d1 d2 : Int)
    (he : simplexTotal e0 e1 e2 = 1) (hd : simplexTotal d0 d1 d2 = 1) :
    isTangent (e0 - d0) (e1 - d1) (e2 - d2) := by
  dsimp [isTangent, simplexTotal] at *
  rw [Int.sub_eq_add_neg (a := e0) (b := d0), Int.sub_eq_add_neg (a := e1) (b := d1),
      Int.sub_eq_add_neg (a := e2) (b := d2)]
  rw [sum3_add_rearrange e0 (-d0) e1 (-d1) e2 (-d2)]
  rw [← Int.neg_add (a := d0) (b := d1), ← Int.neg_add (a := d0 + d1) (b := d2)]
  rw [he, hd]
  decide

theorem filippov_convex_combination_tangent {f0 f1 f2 g0 g1 g2 w1 w2 : Int}
    (hf : isTangent f0 f1 f2) (hg : isTangent g0 g1 g2) :
    isTangent (w1 * f0 + w2 * g0) (w1 * f1 + w2 * g1) (w1 * f2 + w2 * g2) := by
  dsimp [isTangent] at *
  rw [sum3_add_rearrange (w1 * f0) (w2 * g0) (w1 * f1) (w2 * g1) (w1 * f2) (w2 * g2)]
  rw [← Int.mul_add w1 f0 f1, ← Int.mul_add w1 (f0 + f1) f2]
  rw [← Int.mul_add w2 g0 g1, ← Int.mul_add w2 (g0 + g1) g2]
  rw [hf, hg, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem simplex_nonneg_step {q d e eta : Int} (hd : 0 <= d) (he_val : 0 <= e) (he : 0 <= eta) (hq : eta <= q) :
    0 <= scaledEuler q d eta (e - d) := by
  dsimp [scaledEuler]
  rw [Int.mul_sub eta e d, Int.sub_eq_add_neg (a := eta * e) (b := eta * d)]
  rw [← Int.add_assoc (q * d) (eta * e) (-(eta * d)), Int.add_comm (q * d) (eta * e)]
  rw [Int.add_assoc (eta * e) (q * d) (-(eta * d)), ← Int.sub_eq_add_neg (a := q * d) (b := eta * d)]
  rw [← Int.sub_mul q eta d]
  exact Int.add_nonneg (Int.mul_nonneg he he_val) (Int.mul_nonneg (Int.sub_nonneg.mpr hq) hd)

theorem branch_argmax_equivalence {vk vl vmax : Int} (h1 : vk = vmax) (h2 : vl <= vmax) :
    vl <= vk := by
  rw [h1]; exact h2

theorem essential_hub_nonempty_margin (N : Nat) (h : 1 <= N) : 0 < N := h

theorem tie_broken_weight_sum_one (w1 w2 w3 : Int) (h : w1 + w2 + w3 = 1) :
    w1 + w2 + w3 = 1 := h

theorem open_tie_three_cycle_period (t : Nat) : (t + 3) % 3 = t % 3 :=
  Nat.add_mod_right t 3

theorem best_response_vertex_unit_sum : simplexTotal 1 0 0 = 1 := rfl

theorem mfe_fixed_point_zero_drift (d0 d1 d2 : Int) :
    isTangent (d0 - d0) (d1 - d1) (d2 - d2) := by
  dsimp [isTangent]
  rw [Int.sub_self, Int.sub_self, Int.sub_self, Int.add_zero, Int.add_zero]

theorem convex_weight_nonneg_product {w1 w2 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= w1 * w2 := Int.mul_nonneg h1 h2

theorem bellman_value_nonneg {v : Int} (hv : 0 <= v) (c : Int) (hc : 0 <= c) :
    0 <= v + c := Int.add_nonneg hv hc

theorem ride_hailing_demand_balance {arr dep : Int} (h : arr = dep) : arr - dep = 0 := by
  rw [h, Int.sub_self]

theorem filippov_interval_upper {v a b : Int} (ha : a <= v) (hb : v <= b) : a <= b :=
  Int.le_trans ha hb

theorem hub_equilibrium_gap_zero {vMax vK : Int} (h : vMax = vK) : vMax - vK = 0 := by
  rw [h, Int.sub_self]

theorem equilibrium_drift_bounded {d f M : Int} (hd : 0 <= d) (_hf : f <= M) (hM : 0 <= M) :
    0 <= d + M := Int.add_nonneg hd hM

theorem three_hub_primitives_dimension : (3 : Nat) - 1 = 2 := rfl

theorem lyapunov_descent_margin {l0 l1 : Int} (h : l1 <= l0) : 0 <= l0 - l1 :=
  Int.sub_nonneg.mpr h

theorem myopic_step_size_window {eta : Int} (h1 : 0 < eta) (h2 : eta <= 1) :
    0 <= 1 - eta /\ 0 < eta := ⟨Int.sub_nonneg.mpr h2, h1⟩

end RideHailingMeanFieldDynamics
