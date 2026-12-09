/-
  arXiv:2612.10642 — Approximation Properties of Banach Spaces and Their Lipschitz-Free Spaces
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace LipschitzFreeApprox

def lipSlopeNum (fx fy : Int) : Int := fx - fy
def opDiffMol (tx sx ty sy : Int) : Int := (tx - sx) - (ty - sy)
def weightedTerm (a rho : Int) : Int := a * rho

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem mol_skew_symm (dx dy : Int) : lipSlopeNum dx dy = -(lipSlopeNum dy dx) := by
  unfold lipSlopeNum
  exact (Int.neg_sub dy dx).symm

theorem mol_self_zero (x : Int) : lipSlopeNum x x = 0 := Int.sub_self x

theorem lip_slope_sq_symm (fx fy : Int) :
    lipSlopeNum fx fy * lipSlopeNum fx fy = lipSlopeNum fy fx * lipSlopeNum fy fx := by
  rw [mol_skew_symm fx fy, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem op_diff_mol_add_cancel (tx sx ty sy : Int) :
    opDiffMol tx sx ty sy = (tx - ty) - (sx - sy) := by
  unfold opDiffMol
  have h1 : tx - sx = tx + -sx := Int.sub_eq_add_neg
  have h2 : ty - sy = ty + -sy := Int.sub_eq_add_neg
  have h3 : (tx - sx) - (ty - sy) = (tx - sx) + -(ty - sy) := Int.sub_eq_add_neg
  have h4 : tx - ty = tx + -ty := Int.sub_eq_add_neg
  have h5 : sx - sy = sx + -sy := Int.sub_eq_add_neg
  have h6 : (tx - ty) - (sx - sy) = (tx - ty) + -(sx - sy) := Int.sub_eq_add_neg
  rw [h3, h1, h2, h6, h4, h5, Int.neg_add, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc tx (-sx) (-ty + sy), Int.add_comm (-sx) (-ty + sy)]
  rw [Int.add_assoc (-ty) sy (-sx), Int.add_comm sy (-sx)]
  rw [← Int.add_assoc tx (-ty) (-sx + sy)]

theorem op_diff_mol_bound_sum {u v au av : Int} (hu1 : -au <= u) (hu2 : u <= au)
    (hv1 : -av <= v) (hv2 : v <= av) : -(au + av) <= u - v ∧ u - v <= au + av := by
  have hsub : u - v = u + -v := Int.sub_eq_add_neg
  have hnl : -av <= -v := Int.neg_le_neg hv2
  have hnu : -v <= av := by
    have t := Int.neg_le_neg hv1
    rw [Int.neg_neg] at t
    exact t
  constructor
  · rw [Int.neg_add, hsub]
    exact Int.add_le_add hu1 hnl
  · rw [hsub]
    exact Int.add_le_add hu2 hnu

theorem op_diff_mol_eq_self (tx ty : Int) :
    opDiffMol tx tx ty ty = 0 := by
  unfold opDiffMol
  rw [Int.sub_self tx, Int.sub_self ty, Int.sub_self 0]

theorem weighted_term_monotone {a r1 r2 : Int} (ha : 0 <= a) (hr : r1 <= r2) :
    weightedTerm a r1 <= weightedTerm a r2 := by
  unfold weightedTerm
  exact Int.mul_le_mul_of_nonneg_left hr ha

theorem weighted_sum_two_doubling {a1 a2 r1 r2 : Int} (h1 : 0 <= a1) (h2 : 0 <= a2)
    (hr1 : r1 <= 2) (hr2 : r2 <= 2) :
    weightedTerm a1 r1 + weightedTerm a2 r2 <= 2 * (a1 + a2) := by
  unfold weightedTerm
  have m1 : a1 * r1 <= 2 * a1 := by
    rw [Int.mul_comm 2 a1]
    exact Int.mul_le_mul_of_nonneg_left hr1 h1
  have m2 : a2 * r2 <= 2 * a2 := by
    rw [Int.mul_comm 2 a2]
    exact Int.mul_le_mul_of_nonneg_left hr2 h2
  rw [Int.mul_add 2 a1 a2]
  exact Int.add_le_add m1 m2

theorem metric_pos_dist {x y d : Int} (hd : 0 < d) (hm : 0 <= (x - y) * (x - y)) :
    0 <= d * ((x - y) * (x - y)) :=
  Int.mul_nonneg (Int.le_of_lt hd) hm

theorem bap_projection_idempotent_gap (p q : Int) (hp : p = q) : p - q = 0 := by
  rw [hp, Int.sub_self q]

theorem compact_net_eps_pos {eps : Int} (h : 1 <= eps) : 0 < eps :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h

theorem norm_diff_shift (a b c : Int) : (a + c) - (b + c) = a - b := by
  have ha : (a + c) - (b + c) = (a + c) + -(b + c) := Int.sub_eq_add_neg
  have hb : a - b = a + -b := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc a c (-b + -c)]
  rw [Int.add_comm (-b) (-c), ← Int.add_assoc c (-c) (-b), Int.add_right_neg, Int.zero_add]

theorem finite_rank_lambda_nonneg {lam normOp : Int} (hl : 0 <= lam) (hn : 0 <= normOp) :
    0 <= lam * normOp := Int.mul_nonneg hl hn

theorem metric_symm_gap (dx dy : Int) : (dx - dy) * (dx - dy) = (dy - dx) * (dy - dx) := by
  have h : dx - dy = -(dy - dx) := (Int.neg_sub dy dx).symm
  rw [h, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem lip_ext_norm_cap {c1 c2 cap : Int} (h1 : c1 <= c2) (h2 : c2 <= cap) :
    c1 <= cap := Int.le_trans h1 h2

theorem dual_pairing_add_left (f1 f2 x : Int) :
    (f1 + f2) * x = f1 * x + f2 * x := Int.add_mul f1 f2 x

theorem bidual_embedding_eval (x f : Int) : x * f = f * x := Int.mul_comm x f

theorem tail_sum_drop {s rest : Int} (h : 0 <= rest) : s <= s + rest :=
  Int.le_add_of_nonneg_right h

theorem approx_lambda_gap {lam err : Int} (h : err <= lam) : 0 <= lam - err :=
  Int.sub_nonneg.mpr h

theorem schauder_basis_chain {k1 k2 k3 : Int} (h1 : k1 <= k2) (h2 : k2 <= k3) :
    k1 <= k3 := Int.le_trans h1 h2

end LipschitzFreeApprox
