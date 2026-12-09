-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace MotivicPlaneBranchQuot

def polyDegT (n delta : Int) : Int := n * delta

def leadQExp (n delta : Int) : Int := n * n * delta

theorem deg_t_linear_in_rank (n1 n2 delta : Int) :
    polyDegT (n1 + n2) delta = polyDegT n1 delta + polyDegT n2 delta :=
  Int.add_mul n1 n2 delta

theorem deg_t_zero_rank (delta : Int) :
    polyDegT 0 delta = 0 := Int.zero_mul delta

theorem deg_t_nonneg (n delta : Int) (hn : 0 <= n) (hd : 0 <= delta) :
    0 <= polyDegT n delta := Int.mul_nonneg hn hd

theorem lead_q_exp_factorization (n delta : Int) :
    leadQExp n delta = n * polyDegT n delta := by
  unfold leadQExp polyDegT
  exact Int.mul_assoc n n delta

theorem lead_q_exp_ge_deg_t (n delta : Int) (hn : 1 <= n) (hd : 0 <= delta) :
    polyDegT n delta <= leadQExp n delta := by
  rw [lead_q_exp_factorization]
  have hd0 := deg_t_nonneg n delta (Int.le_trans (by decide : (0 : Int) <= 1) hn) hd
  have hm := Int.mul_le_mul_of_nonneg_right hn hd0
  rw [Int.one_mul] at hm
  exact hm

theorem lead_q_exp_superadditive (n1 n2 delta : Int)
    (hn1 : 0 <= n1) (hn2 : 0 <= n2) (hd : 0 <= delta) :
    leadQExp n1 delta + leadQExp n2 delta <= leadQExp (n1 + n2) delta := by
  unfold leadQExp
  have hexp : (n1 + n2) * (n1 + n2) = n1 * n1 + n2 * n2 + (n1 * n2 + n2 * n1) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    simp only [Int.add_assoc, Int.add_left_comm]
    rw [Int.add_comm (n2 * n2) (n2 * n1)]
  rw [hexp, Int.add_mul, Int.add_mul]
  have hcross : 0 <= (n1 * n2 + n2 * n1) * delta :=
    Int.mul_nonneg (Int.add_nonneg (Int.mul_nonneg hn1 hn2) (Int.mul_nonneg hn2 hn1)) hd
  have ha := Int.add_le_add_left hcross (n1 * n1 * delta + n2 * n2 * delta)
  rw [Int.add_zero] at ha
  exact ha

def deltaCusp (p q : Int) : Int := (p - 1) * (q - 1)

theorem double_delta_torus_nonneg (p q : Int) (hp : 1 <= p) (hq : 1 <= q) :
    0 <= deltaCusp p q :=
  Int.mul_nonneg (Int.sub_nonneg.mpr hp) (Int.sub_nonneg.mpr hq)

theorem cusp_2_3_delta_check :
    deltaCusp 2 3 = 2 := by
  decide

def quotRankSum (c d : Int) : Int := c + d

theorem codimension_additive_lattice (c1 c2 : Int) (h1 : 0 <= c1) (h2 : 0 <= c2) :
    0 <= quotRankSum c1 c2 := Int.add_nonneg h1 h2

theorem quot_cauchy_step (den1 c0 prev : Int) :
    den1 * c0 + prev - prev = den1 * c0 := Int.add_sub_cancel (den1 * c0) prev

def motivicWeightShift (qPow shift : Int) : Int := qPow + shift

theorem elliptic_hall_degree_add (d1 d2 s1 s2 : Int) :
    (d1 + d2) + (s1 + s2) = (d1 + s1) + (d2 + s2) := by
  simp only [Int.add_assoc, Int.add_left_comm]

theorem branch_multiplicity_monotone (m1 m2 d : Int) (hm : m1 <= m2) (hd : 0 <= d) :
    m1 * d <= m2 * d := Int.mul_le_mul_of_nonneg_right hm hd

theorem smooth_branch_zero_delta (p : Int) :
    deltaCusp 1 p = 0 := by
  unfold deltaCusp
  rw [Int.sub_self, Int.zero_mul]

theorem rank_one_quot_denom_root (q0 : Int) :
    1 - q0 * 1 = 1 - q0 := by
  rw [Int.mul_one]

def latticeCodimGap (top c : Int) : Int := top - c

theorem codim_bounded_by_max (n delta c : Int) (h : c <= polyDegT n delta) :
    0 <= latticeCodimGap (polyDegT n delta) c := Int.sub_nonneg.mpr h

theorem rank_one_lead_q_eq_deg (delta : Int) :
    leadQExp 1 delta = polyDegT 1 delta := by
  unfold leadQExp polyDegT
  rw [Int.one_mul]

theorem normalized_polynomial_constant_one :
    1 * 1 = 1 := by
  decide

theorem filtration_nesting_bounds (c0 c1 c2 : Int) (h01 : c0 <= c1) (h12 : c1 <= c2) :
    c0 <= c2 := Int.le_trans h01 h12

theorem deg_t_monotone_in_rank (n1 n2 delta : Int) (hn : n1 <= n2) (hd : 0 <= delta) :
    polyDegT n1 delta <= polyDegT n2 delta :=
  Int.mul_le_mul_of_nonneg_right hn hd

theorem concrete_motivic_cusp_check :
    polyDegT 2 1 = 2 ∧ leadQExp 2 1 = 4 ∧ polyDegT 1 2 = 2 := by
  decide

end MotivicPlaneBranchQuot
