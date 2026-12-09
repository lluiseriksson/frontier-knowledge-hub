/-
  arXiv:2612.10765 — Neutrino Decoherence Population-Preserving Purity & Renyi-2 Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NeutrinoRenyiPurityPlateau

def trace2 (p1 p2 : Int) : Int := p1 + p2
def purity2 (p1 p2 c : Int) : Int := p1 * p1 + p2 * p2 + 2 * (c * c)
def diagPurity (p1 p2 : Int) : Int := p1 * p1 + p2 * p2

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

private theorem add_left_cancel_sub (z a b : Int) : (z + a) - (z + b) = a - b := by
  rw [Int.add_comm z a, Int.sub_eq_add_neg, Int.neg_add, Int.add_comm (-z) (-b)]
  rw [Int.add_assoc a z (-b + -z), Int.add_comm z (-b + -z), Int.add_assoc (-b) (-z) z]
  rw [Int.add_left_neg, Int.add_zero, ← Int.sub_eq_add_neg]

private theorem two_sq_gap (a b : Int) :
    2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
  have hp : (a + b) * (a + b) = (a * a + b * b) + (a * b + a * b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]
    rw [← Int.add_assoc (a * a + a * b) (a * b) (b * b), Int.add_assoc (a * a) (a * b) (a * b)]
    rw [Int.add_comm (a * a) (a * b + a * b), Int.add_assoc (a * b + a * b) (a * a) (b * b)]
    exact Int.add_comm (a * b + a * b) (a * a + b * b)
  rw [Int.two_mul (a * a + b * b), hp, add_left_cancel_sub]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
  have hs0 : a * a - a * b = a * a + -(a * b) := Int.sub_eq_add_neg
  have hs1 : b * b - a * b = b * b + -(a * b) := Int.sub_eq_add_neg
  have hs2 : a * a + -(a * b) - (a * b - b * b) = a * a + -(a * b) + -(a * b - b * b) := Int.sub_eq_add_neg
  rw [hs0, hs2, Int.neg_sub, hs1]
  rw [Int.add_assoc (a * a) (-(a * b)) (b * b + -(a * b)), Int.add_comm (-(a * b)) (b * b + -(a * b))]
  rw [Int.add_assoc (b * b) (-(a * b)) (-(a * b)), ← Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  have hn : -(a * b) + -(a * b) = -(a * b + a * b) := (Int.neg_add).symm
  rw [hn, ← Int.sub_eq_add_neg]

theorem purity_nonneg (p1 p2 c : Int) : 0 <= purity2 p1 p2 c := by
  unfold purity2
  have hc : 0 <= 2 * (c * c) := Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (sq_nonneg_int c)
  exact Int.add_nonneg (Int.add_nonneg (sq_nonneg_int p1) (sq_nonneg_int p2)) hc

theorem diag_purity_nonneg (p1 p2 : Int) : 0 <= diagPurity p1 p2 :=
  Int.add_nonneg (sq_nonneg_int p1) (sq_nonneg_int p2)

theorem purity_ge_diag (p1 p2 c : Int) : diagPurity p1 p2 <= purity2 p1 p2 c := by
  unfold diagPurity purity2
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (sq_nonneg_int c))

theorem purity_incoherent (p1 p2 : Int) : purity2 p1 p2 0 = diagPurity p1 p2 := by
  unfold purity2 diagPurity
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem purity_lower_identity (p1 p2 c : Int) :
    2 * purity2 p1 p2 c - trace2 p1 p2 * trace2 p1 p2 =
      (p1 - p2) * (p1 - p2) + 4 * (c * c) := by
  unfold purity2 trace2
  rw [Int.mul_add 2 (p1 * p1 + p2 * p2) (2 * (c * c))]
  rw [← Int.mul_assoc 2 2 (c * c)]
  have h4 : (2 : Int) * 2 = 4 := rfl
  rw [h4, Int.add_comm (2 * (p1 * p1 + p2 * p2)) (4 * (c * c))]
  rw [Int.sub_eq_add_neg, Int.add_assoc (4 * (c * c)) (2 * (p1 * p1 + p2 * p2)) (-((p1 + p2) * (p1 + p2)))]
  have hs : 2 * (p1 * p1 + p2 * p2) + -((p1 + p2) * (p1 + p2)) =
      2 * (p1 * p1 + p2 * p2) - (p1 + p2) * (p1 + p2) := (Int.sub_eq_add_neg).symm
  rw [hs, two_sq_gap]
  exact Int.add_comm (4 * (c * c)) ((p1 - p2) * (p1 - p2))

theorem purity_lower_bound (p1 p2 c : Int) :
    trace2 p1 p2 * trace2 p1 p2 <= 2 * purity2 p1 p2 c := by
  have hd : 0 <= 2 * purity2 p1 p2 c - trace2 p1 p2 * trace2 p1 p2 := by
    rw [purity_lower_identity]
    exact Int.add_nonneg (sq_nonneg_int (p1 - p2))
      (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 4)) (sq_nonneg_int c))
  exact Int.sub_nonneg.mp hd

theorem diag_purity_lower_bound (p1 p2 : Int) :
    trace2 p1 p2 * trace2 p1 p2 <= 2 * diagPurity p1 p2 := by
  rw [← purity_incoherent]
  exact purity_lower_bound p1 p2 0

theorem purity_min_attained (p : Int) :
    2 * purity2 p p 0 = trace2 p p * trace2 p p := by
  have h := purity_lower_identity p p 0
  rw [Int.sub_self, Int.mul_zero 0, Int.mul_zero 4, Int.add_zero] at h
  exact Int.sub_eq_zero.mp h

theorem purity_trace_sq_gap (p1 p2 c : Int) :
    trace2 p1 p2 * trace2 p1 p2 - purity2 p1 p2 c = 2 * (p1 * p2 - c * c) := by
  unfold trace2 purity2
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm p2 p1]
  rw [← Int.add_assoc (p1 * p1 + p1 * p2) (p1 * p2) (p2 * p2)]
  rw [Int.add_assoc (p1 * p1) (p1 * p2) (p1 * p2)]
  rw [Int.add_comm (p1 * p1) (p1 * p2 + p1 * p2)]
  rw [Int.add_assoc (p1 * p2 + p1 * p2) (p1 * p1) (p2 * p2), ← Int.two_mul (p1 * p2)]
  have hs :
      2 * (p1 * p2) + (p1 * p1 + p2 * p2) - (p1 * p1 + p2 * p2 + 2 * (c * c)) =
      2 * (p1 * p2) - 2 * (c * c) := by
    rw [Int.add_comm (2 * (p1 * p2)) (p1 * p1 + p2 * p2)]
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_comm (-(p1 * p1 + p2 * p2)) (-(2 * (c * c)))]
    rw [Int.add_assoc (p1 * p1 + p2 * p2) (2 * (p1 * p2)) (-(2 * (c * c)) + -(p1 * p1 + p2 * p2))]
    rw [Int.add_comm (p1 * p1 + p2 * p2) (2 * (p1 * p2) + (-(2 * (c * c)) + -(p1 * p1 + p2 * p2)))]
    rw [← Int.add_assoc (2 * (p1 * p2)) (-(2 * (c * c))) (-(p1 * p1 + p2 * p2))]
    rw [Int.add_assoc (2 * (p1 * p2) + -(2 * (c * c))) (-(p1 * p1 + p2 * p2)) (p1 * p1 + p2 * p2)]
    rw [Int.add_left_neg, Int.add_zero, ← Int.sub_eq_add_neg]
  rw [hs, Int.mul_sub]

theorem purity_upper_bound {p1 p2 c : Int} (hpsd : c * c <= p1 * p2) :
    purity2 p1 p2 c <= trace2 p1 p2 * trace2 p1 p2 := by
  have hd : 0 <= trace2 p1 p2 * trace2 p1 p2 - purity2 p1 p2 c := by
    rw [purity_trace_sq_gap]
    exact Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.sub_nonneg.mpr hpsd)
  exact Int.sub_nonneg.mp hd

theorem purity_pure_state_eq {p1 p2 c : Int} (hpure : c * c = p1 * p2) :
    purity2 p1 p2 c = trace2 p1 p2 * trace2 p1 p2 := by
  have h := purity_trace_sq_gap p1 p2 c
  rw [hpure, Int.sub_self, Int.mul_zero] at h
  exact (Int.sub_eq_zero.mp h).symm

theorem purity_decoherence_monotone {p1 p2 c1 c2 : Int} (hc1 : 0 <= c1) (hle : c1 <= c2) :
    purity2 p1 p2 c1 <= purity2 p1 p2 c2 := by
  unfold purity2
  have hc2 : 0 <= c2 := Int.le_trans hc1 hle
  have hsq : c1 * c1 <= c2 * c2 := Int.mul_le_mul hle hle hc1 hc2
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hsq (by decide : (0 : Int) <= 2)) (p1 * p1 + p2 * p2)

theorem purity_coherence_even (p1 p2 c : Int) :
    purity2 p1 p2 (-c) = purity2 p1 p2 c := by
  unfold purity2
  rw [Int.neg_mul_neg]

theorem purity_swap_flavors (p1 p2 c : Int) :
    purity2 p1 p2 c = purity2 p2 p1 c := by
  unfold purity2
  rw [Int.add_comm (p1 * p1) (p2 * p2)]

theorem trace2_symm (p1 p2 : Int) : trace2 p1 p2 = trace2 p2 p1 :=
  Int.add_comm p1 p2

theorem trace2_nonneg {p1 p2 : Int} (h1 : 0 <= p1) (h2 : 0 <= p2) : 0 <= trace2 p1 p2 :=
  Int.add_nonneg h1 h2

theorem purity_scale (k p1 p2 c : Int) :
    purity2 (k * p1) (k * p2) (k * c) = (k * k) * purity2 p1 p2 c := by
  unfold purity2
  have sqs : ∀ a : Int, (k * a) * (k * a) = (k * k) * (a * a) := by
    intro a
    rw [Int.mul_assoc k a (k * a), Int.mul_comm a (k * a), Int.mul_assoc k a a, ← Int.mul_assoc k k (a * a)]
  rw [sqs p1, sqs p2, sqs c]
  rw [← Int.mul_assoc 2 (k * k) (c * c), Int.mul_comm 2 (k * k), Int.mul_assoc (k * k) 2 (c * c)]
  rw [← Int.mul_add (k * k) (p1 * p1) (p2 * p2), ← Int.mul_add (k * k) (p1 * p1 + p2 * p2) (2 * (c * c))]

theorem diag_purity_symm (p1 p2 : Int) : diagPurity p1 p2 = diagPurity p2 p1 :=
  Int.add_comm (p1 * p1) (p2 * p2)

theorem purity_equal_incoherent (p : Int) : purity2 p p 0 = 2 * (p * p) := by
  unfold purity2
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero, Int.two_mul]

theorem purity_zero_state : purity2 0 0 0 = 0 := rfl

end NeutrinoRenyiPurityPlateau
