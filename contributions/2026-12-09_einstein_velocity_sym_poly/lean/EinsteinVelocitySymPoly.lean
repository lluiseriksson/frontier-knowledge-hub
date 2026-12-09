/-
  arXiv:2612.10766 — Relativistic Velocity Addition & Symmetric Polynomial Enclosure Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace EinsteinVelocitySymPoly

def eNum (s u v : Int) : Int := s * (u + v)
def eDen (s u v : Int) : Int := s * s + u * v
def cayleyP (s v : Int) : Int := s + v
def cayleyM (s v : Int) : Int := s - v

private theorem two_prod_swap (a b c d : Int) : (a * b) * (c * d) = (a * c) * (b * d) := by
  rw [Int.mul_assoc a b (c * d), Int.mul_assoc a c (b * d)]
  have h : b * (c * d) = c * (b * d) := by
    rw [← Int.mul_assoc b c d, Int.mul_comm b c, Int.mul_assoc c b d]
  rw [h]

private theorem diff_sq_mul (a b : Int) : (a + b) * (a - b) = a * a - b * b := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
  have hs1 : a * a - a * b = a * a + -(a * b) := Int.sub_eq_add_neg
  have hs2 : a * b - b * b = a * b + -(b * b) := Int.sub_eq_add_neg
  rw [hs1, hs2, Int.add_assoc (a * a) (-(a * b)) (a * b + -(b * b))]
  rw [← Int.add_assoc (-(a * b)) (a * b) (-(b * b)), Int.add_left_neg, Int.zero_add]
  exact (Int.sub_eq_add_neg).symm

theorem e_den_sub_num (s u v : Int) :
    eDen s u v - eNum s u v = (s - u) * (s - v) := by
  unfold eDen eNum
  rw [Int.mul_add s u v, Int.sub_mul s u (s - v), Int.mul_sub s s v, Int.mul_sub u s v]
  rw [Int.mul_comm u s]
  have ha1 : (s * s + u * v) - (s * u + s * v) = (s * s + u * v) + -(s * u + s * v) := Int.sub_eq_add_neg
  have hb1 : (s * s - s * v) - (s * u - u * v) = (s * s - s * v) + -(s * u - u * v) := Int.sub_eq_add_neg
  have hb2 : s * s - s * v = s * s + -(s * v) := Int.sub_eq_add_neg
  have hb3 : u * v - s * u = u * v + -(s * u) := Int.sub_eq_add_neg
  rw [ha1, hb1, Int.neg_add, Int.neg_sub, hb2, hb3]
  rw [Int.add_assoc (s * s) (u * v) (-(s * u) + -(s * v)), Int.add_comm (u * v) (-(s * u) + -(s * v))]
  rw [Int.add_assoc (-(s * u)) (-(s * v)) (u * v), Int.add_comm (-(s * u)) (-(s * v) + u * v)]
  rw [Int.add_assoc (-(s * v)) (u * v) (-(s * u)), ← Int.add_assoc (s * s) (-(s * v)) (u * v + -(s * u))]

theorem e_den_add_num (s u v : Int) :
    eDen s u v + eNum s u v = (s + u) * (s + v) := by
  unfold eDen eNum
  rw [Int.mul_add s u v, Int.add_mul s u (s + v), Int.mul_add s s v, Int.mul_add u s v]
  rw [Int.mul_comm u s]
  rw [Int.add_assoc (s * s) (u * v) (s * u + s * v), Int.add_comm (u * v) (s * u + s * v)]
  rw [Int.add_assoc (s * u) (s * v) (u * v), ← Int.add_assoc (s * s) (s * u) (s * v + u * v)]
  rw [Int.add_comm (s * v) (u * v)]
  rw [Int.add_assoc (s * s) (s * u) (u * v + s * v), Int.add_comm (s * u) (u * v + s * v)]
  rw [Int.add_assoc (u * v) (s * v) (s * u), Int.add_comm (u * v) (s * v + s * u)]
  rw [Int.add_assoc (s * v) (s * u) (u * v), ← Int.add_assoc (s * s) (s * v) (s * u + u * v)]

theorem e_subluminal_upper {s u v : Int} (hu : u < s) (hv : v < s) :
    eNum s u v < eDen s u v := by
  have hd : 0 < eDen s u v - eNum s u v := by
    rw [e_den_sub_num]
    exact Int.mul_pos (Int.sub_pos.mpr hu) (Int.sub_pos.mpr hv)
  exact Int.sub_pos.mp hd

theorem e_subluminal_lower {s u v : Int} (hu : -s < u) (hv : -s < v) :
    -(eDen s u v) < eNum s u v := by
  have hs1 : 0 < s + u := by
    have h := Int.sub_pos.mpr hu
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm u s] at h
    exact h
  have hs2 : 0 < s + v := by
    have h := Int.sub_pos.mpr hv
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm v s] at h
    exact h
  have hsum : 0 < eDen s u v + eNum s u v := by
    rw [e_den_add_num]
    exact Int.mul_pos hs1 hs2
  have hd : 0 < eNum s u v - -(eDen s u v) := by
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm (eNum s u v) (eDen s u v)]
    exact hsum
  exact Int.sub_pos.mp hd

theorem e_rapidity_product_gap (s u v : Int) :
    eDen s u v * eDen s u v - eNum s u v * eNum s u v =
      (s * s - u * u) * (s * s - v * v) := by
  rw [← diff_sq_mul (eDen s u v) (eNum s u v)]
  rw [e_den_add_num, e_den_sub_num, two_prod_swap, diff_sq_mul s u, diff_sq_mul s v]

theorem e_num_comm (s u v : Int) : eNum s u v = eNum s v u := by
  unfold eNum
  rw [Int.add_comm u v]

theorem e_den_comm (s u v : Int) : eDen s u v = eDen s v u := by
  unfold eDen
  rw [Int.mul_comm u v]

theorem e_num_zero_right (s u : Int) : eNum s u 0 = s * u := by
  unfold eNum
  rw [Int.add_zero]

theorem e_den_zero_right (s u : Int) : eDen s u 0 = s * s := by
  unfold eDen
  rw [Int.mul_zero, Int.add_zero]

theorem e_num_zero_left (s v : Int) : eNum s 0 v = s * v := by
  unfold eNum
  rw [Int.zero_add]

theorem e_den_zero_left (s v : Int) : eDen s 0 v = s * s := by
  unfold eDen
  rw [Int.zero_mul, Int.add_zero]

theorem e_num_neg_pair (s u v : Int) : eNum s (-u) (-v) = -(eNum s u v) := by
  unfold eNum
  rw [← Int.neg_add, Int.mul_neg]

theorem e_den_neg_pair (s u v : Int) : eDen s (-u) (-v) = eDen s u v := by
  unfold eDen
  rw [Int.neg_mul_neg]

theorem e_num_opposite (s u : Int) : eNum s u (-u) = 0 := by
  unfold eNum
  rw [Int.add_right_neg, Int.mul_zero]

theorem e_den_opposite_nonneg {s u : Int} (hlo : -s <= u) (hhi : u <= s) :
    0 <= eDen s u (-u) := by
  unfold eDen
  rw [Int.mul_neg, ← Int.sub_eq_add_neg, ← diff_sq_mul s u]
  have hs1 : 0 <= s + u := by
    have h := Int.sub_nonneg.mpr hlo
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm u s] at h
    exact h
  exact Int.mul_nonneg hs1 (Int.sub_nonneg.mpr hhi)

theorem e_den_opposite_pos {s u : Int} (hlo : -s < u) (hhi : u < s) :
    0 < eDen s u (-u) := by
  unfold eDen
  rw [Int.mul_neg, ← Int.sub_eq_add_neg, ← diff_sq_mul s u]
  have hs1 : 0 < s + u := by
    have h := Int.sub_pos.mpr hlo
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm u s] at h
    exact h
  exact Int.mul_pos hs1 (Int.sub_pos.mpr hhi)

theorem e_nonneg_cone_num {s u v : Int} (hs : 0 <= s) (hu : 0 <= u) (hv : 0 <= v) :
    0 <= eNum s u v := by
  unfold eNum
  exact Int.mul_nonneg hs (Int.add_nonneg hu hv)

theorem e_nonneg_cone_den {s u v : Int} (hu : 0 <= u) (hv : 0 <= v) :
    s * s <= eDen s u v := by
  unfold eDen
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hu hv)

theorem e_cayley_mul_pos {s u v : Int} :
    cayleyP s u * cayleyP s v = eDen s u v + eNum s u v := by
  unfold cayleyP
  exact (e_den_add_num s u v).symm

theorem e_cayley_mul_neg {s u v : Int} :
    cayleyM s u * cayleyM s v = eDen s u v - eNum s u v := by
  unfold cayleyM
  exact (e_den_sub_num s u v).symm

end EinsteinVelocitySymPoly
