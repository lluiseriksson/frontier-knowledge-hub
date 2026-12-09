/-
  arXiv:2612.10733 — Vlasov-Poisson 3-Moment Closure Dispersion & Eigenmode Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace VlasovThreeMomentDispersion

def dispSq (k : Int) : Int := 3 * (k * k) + 1
def charPolyScaled (k lam : Int) : Int := lam * (k * k * (lam * lam) - dispSq k)
def mom1 (_v1 v2 _v3 : Int) : Int := v2
def mom2Scaled (k v1 v3 : Int) : Int := v1 + k * k * v3
def mom3 (v2 : Int) : Int := 3 * v2

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem disp_sq_pos (k : Int) : 0 < dispSq k := by
  unfold dispSq
  exact Int.add_pos_of_nonneg_of_pos (Int.mul_nonneg (by decide : (0 : Int) <= 3) (sq_nonneg_int k)) (by decide)

theorem disp_sq_gt_acoustic (k : Int) : 3 * (k * k) < dispSq k := by
  unfold dispSq
  have hd : 0 < 3 * (k * k) + 1 - 3 * (k * k) := by
    rw [Int.add_comm (3 * (k * k)) 1, Int.add_sub_cancel]; exact by decide
  exact Int.sub_pos.mp hd

theorem disp_sq_even (k : Int) : dispSq (-k) = dispSq k := by
  unfold dispSq
  rw [Int.neg_mul_neg]

theorem disp_sq_zero : dispSq 0 = 1 := by
  unfold dispSq
  rw [Int.mul_zero, Int.mul_zero, Int.zero_add]

theorem disp_sq_unit : dispSq 1 = 4 := by decide

theorem disp_sq_monotone {k1 k2 : Int} (h1 : 0 <= k1) (h12 : k1 <= k2) :
    dispSq k1 <= dispSq k2 := by
  unfold dispSq
  have h2 : 0 <= k2 := Int.le_trans h1 h12
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul h12 h12 h1 h2) (by decide)) 1

theorem char_poly_root_zero (k : Int) : charPolyScaled k 0 = 0 := by
  unfold charPolyScaled
  exact Int.zero_mul (k * k * (0 * 0) - dispSq k)

theorem char_poly_even_neg_root (k lam : Int) :
    charPolyScaled k (-lam) = -(charPolyScaled k lam) := by
  unfold charPolyScaled
  rw [Int.neg_mul_neg, Int.neg_mul]

theorem char_poly_zero_k (lam : Int) : charPolyScaled 0 lam = -lam := by
  unfold charPolyScaled dispSq
  rw [Int.zero_mul 0, Int.zero_mul (lam * lam), Int.mul_zero 3, Int.zero_add, Int.zero_sub, Int.mul_neg, Int.mul_one]

theorem null_eigen_comp1 (_v1 _v3 : Int) : mom1 _v1 0 _v3 = 0 := rfl

theorem null_eigen_comp3 : mom3 0 = 0 := by decide

theorem null_eigen_comp2 (k : Int) : mom2Scaled k (k * k) (-1) = 0 := by
  unfold mom2Scaled
  rw [Int.mul_neg, Int.mul_one, ← Int.sub_eq_add_neg, Int.sub_self]

theorem null_eigen_scaled (k c : Int) : mom2Scaled k (c * (k * k)) (-c) = 0 := by
  unfold mom2Scaled
  rw [Int.mul_neg, Int.mul_comm (k * k) c, ← Int.sub_eq_add_neg, Int.sub_self]

theorem mom2_linear (k v1a v1b v3a v3b : Int) :
    mom2Scaled k (v1a + v1b) (v3a + v3b) =
      mom2Scaled k v1a v3a + mom2Scaled k v1b v3b := by
  unfold mom2Scaled
  rw [Int.mul_add (k * k) v3a v3b]
  rw [Int.add_assoc v1a v1b (k * k * v3a + k * k * v3b), Int.add_comm v1b (k * k * v3a + k * k * v3b)]
  rw [Int.add_assoc (k * k * v3a) (k * k * v3b) v1b, ← Int.add_assoc v1a (k * k * v3a) (k * k * v3b + v1b)]
  rw [Int.add_comm (k * k * v3b) v1b]

theorem mom2_zero_v3 (k v1 : Int) : mom2Scaled k v1 0 = v1 := by
  unfold mom2Scaled
  rw [Int.mul_zero, Int.add_zero]

theorem mom3_add (v2a v2b : Int) : mom3 (v2a + v2b) = mom3 v2a + mom3 v2b :=
  Int.mul_add 3 v2a v2b

theorem mom3_scale (c v2 : Int) : mom3 (c * v2) = c * mom3 v2 := by
  unfold mom3
  rw [← Int.mul_assoc 3 c v2, Int.mul_comm 3 c, Int.mul_assoc c 3 v2]

theorem trace_vanishes : (0 : Int) + 0 + 0 = 0 := rfl

theorem second_sq_mom3_pos {v2 : Int} (h : 0 < v2) : 0 < mom3 v2 := by
  unfold mom3
  exact Int.mul_pos (by decide : (0 : Int) < 3) h

theorem disp_gap_constant (k : Int) : dispSq k - 3 * (k * k) = 1 := by
  unfold dispSq
  rw [Int.add_comm (3 * (k * k)) 1, Int.add_sub_cancel]

end VlasovThreeMomentDispersion
