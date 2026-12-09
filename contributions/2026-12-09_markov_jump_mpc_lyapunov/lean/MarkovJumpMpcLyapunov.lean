/-
  arXiv:2612.10735 — Markov Jump Empirical Simplex & Lyapunov Growth Envelope Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MarkovJumpMpcLyapunov

def empTotal3 (n1 n2 n3 : Int) : Int := n1 + n2 + n3
def lyapStep (eta v : Int) : Int := eta * v
def convexRow3 (p1 p2 p3 v1 v2 v3 : Int) : Int := p1 * v1 + p2 * v2 + p3 * v3

theorem emp_total_nonneg {n1 n2 n3 : Int} (h1 : 0 <= n1) (h2 : 0 <= n2) (h3 : 0 <= n3) :
    0 <= empTotal3 n1 n2 n3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem emp_first_le_total {n1 n2 n3 : Int} (h2 : 0 <= n2) (h3 : 0 <= n3) :
    n1 <= empTotal3 n1 n2 n3 := by
  unfold empTotal3
  exact Int.le_trans (Int.le_add_of_nonneg_right h2) (Int.le_add_of_nonneg_right h3)

theorem emp_second_le_total {n1 n2 n3 : Int} (h1 : 0 <= n1) (h3 : 0 <= n3) :
    n2 <= empTotal3 n1 n2 n3 := by
  unfold empTotal3
  exact Int.le_trans (Int.le_add_of_nonneg_left h1) (Int.le_add_of_nonneg_right h3)

theorem emp_third_le_total {n1 n2 n3 : Int} (h1 : 0 <= n1) (h2 : 0 <= n2) :
    n3 <= empTotal3 n1 n2 n3 := by
  unfold empTotal3
  exact Int.le_add_of_nonneg_left (Int.add_nonneg h1 h2)

theorem emp_total_pos_of_first {n1 n2 n3 : Int} (h1 : 0 < n1) (h2 : 0 <= n2) (h3 : 0 <= n3) :
    0 < empTotal3 n1 n2 n3 := by
  unfold empTotal3
  exact Int.add_pos_of_pos_of_nonneg (Int.add_pos_of_pos_of_nonneg h1 h2) h3

theorem emp_total_monotone {n1a n1b n2 n3 : Int} (h : n1a <= n1b) :
    empTotal3 n1a n2 n3 <= empTotal3 n1b n2 n3 := by
  unfold empTotal3
  exact Int.add_le_add_right (Int.add_le_add_right h n2) n3

theorem emp_total_zero : empTotal3 0 0 0 = 0 := rfl

theorem lyap_step_ge_self {eta s v : Int} (_hs : 0 < s) (he : s <= eta) (hv : 0 <= v) :
    s * v <= lyapStep eta v := by
  unfold lyapStep
  exact Int.mul_le_mul_of_nonneg_right he hv

theorem lyap_two_step_bound {v0 v1 v2 eta : Int} (he : 0 <= eta)
    (h1 : v1 <= lyapStep eta v0) (h2 : v2 <= lyapStep eta v1) :
    v2 <= eta * eta * v0 := by
  unfold lyapStep at h1 h2
  have hm := Int.mul_le_mul_of_nonneg_left h1 he
  rw [← Int.mul_assoc eta eta v0] at hm
  exact Int.le_trans h2 hm

theorem lyap_three_step_bound {v0 v1 v2 v3 eta : Int} (he : 0 <= eta)
    (h1 : v1 <= lyapStep eta v0) (h2 : v2 <= lyapStep eta v1) (h3 : v3 <= lyapStep eta v2) :
    v3 <= eta * eta * eta * v0 := by
  have hb2 : v2 <= eta * eta * v0 := lyap_two_step_bound he h1 h2
  unfold lyapStep at h3
  have hm := Int.mul_le_mul_of_nonneg_left hb2 he
  rw [← Int.mul_assoc eta (eta * eta) v0] at hm
  have hre : eta * (eta * eta) = eta * eta * eta := (Int.mul_assoc eta eta eta).symm
  rw [hre] at hm
  exact Int.le_trans h3 hm

theorem lyap_step_nonneg {eta v : Int} (he : 0 <= eta) (hv : 0 <= v) : 0 <= lyapStep eta v :=
  Int.mul_nonneg he hv

theorem lyap_step_monotone_v {eta v1 v2 : Int} (he : 0 <= eta) (hv : v1 <= v2) :
    lyapStep eta v1 <= lyapStep eta v2 :=
  Int.mul_le_mul_of_nonneg_left hv he

theorem lyap_step_zero_v (eta : Int) : lyapStep eta 0 = 0 := Int.mul_zero eta

theorem convex_row_le_max {p1 p2 p3 v1 v2 v3 vMax : Int}
    (hp1 : 0 <= p1) (hp2 : 0 <= p2) (hp3 : 0 <= p3)
    (hv1 : v1 <= vMax) (hv2 : v2 <= vMax) (hv3 : v3 <= vMax) :
    convexRow3 p1 p2 p3 v1 v2 v3 <= empTotal3 p1 p2 p3 * vMax := by
  unfold convexRow3 empTotal3
  have hsum := Int.add_le_add
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hv1 hp1) (Int.mul_le_mul_of_nonneg_left hv2 hp2))
    (Int.mul_le_mul_of_nonneg_left hv3 hp3)
  rw [← Int.add_mul p1 p2 vMax, ← Int.add_mul (p1 + p2) p3 vMax] at hsum
  exact hsum

theorem convex_row_ge_min {p1 p2 p3 v1 v2 v3 vMin : Int}
    (hp1 : 0 <= p1) (hp2 : 0 <= p2) (hp3 : 0 <= p3)
    (hv1 : vMin <= v1) (hv2 : vMin <= v2) (hv3 : vMin <= v3) :
    empTotal3 p1 p2 p3 * vMin <= convexRow3 p1 p2 p3 v1 v2 v3 := by
  unfold convexRow3 empTotal3
  have hsum := Int.add_le_add
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hv1 hp1) (Int.mul_le_mul_of_nonneg_left hv2 hp2))
    (Int.mul_le_mul_of_nonneg_left hv3 hp3)
  rw [← Int.add_mul p1 p2 vMin, ← Int.add_mul (p1 + p2) p3 vMin] at hsum
  exact hsum

theorem convex_row_const (p1 p2 p3 v : Int) :
    convexRow3 p1 p2 p3 v v v = empTotal3 p1 p2 p3 * v := by
  unfold convexRow3 empTotal3
  rw [← Int.add_mul, ← Int.add_mul]

theorem convex_row_nonneg {p1 p2 p3 v1 v2 v3 : Int}
    (hp1 : 0 <= p1) (hp2 : 0 <= p2) (hp3 : 0 <= p3)
    (hv1 : 0 <= v1) (hv2 : 0 <= v2) (hv3 : 0 <= v3) :
    0 <= convexRow3 p1 p2 p3 v1 v2 v3 :=
  Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hp1 hv1) (Int.mul_nonneg hp2 hv2)) (Int.mul_nonneg hp3 hv3)

theorem convex_row_scale_v (p1 p2 p3 k v1 v2 v3 : Int) :
    convexRow3 p1 p2 p3 (k * v1) (k * v2) (k * v3) = k * convexRow3 p1 p2 p3 v1 v2 v3 := by
  unfold convexRow3
  have hswap : ∀ p v : Int, p * (k * v) = k * (p * v) := by
    intro p v
    rw [← Int.mul_assoc p k v, Int.mul_comm p k, Int.mul_assoc k p v]
  rw [hswap p1 v1, hswap p2 v2, hswap p3 v3, ← Int.mul_add, ← Int.mul_add]

theorem convex_row_basis_one (v1 v2 v3 : Int) : convexRow3 1 0 0 v1 v2 v3 = v1 := by
  unfold convexRow3
  rw [Int.one_mul, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

theorem convex_row_zero_vals (p1 p2 p3 : Int) : convexRow3 p1 p2 p3 0 0 0 = 0 := by
  unfold convexRow3
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

end MarkovJumpMpcLyapunov
