/-
  arXiv:2612.10798 — Beris-Edwards Traceless Q-Tensor Deviator & Co-Rotational Identities
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BerisEdwardsTracelessQ

def trace3 (d1 d2 d3 : Int) : Int := d1 + d2 + d3

def devTrace3 (m1 m2 m3 : Int) : Int := 3 * trace3 m1 m2 m3 - 3 * (m1 + m2 + m3)

def frobSq2x2 (q11 q12 q22 : Int) : Int := q11 * q11 + 2 * (q12 * q12) + q22 * q22

def stressSymSq (q11 q12 : Int) : Int := 2 * (q11 * q11 + q12 * q12)

theorem be_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem devTrace3_zero (m1 m2 m3 : Int) : devTrace3 m1 m2 m3 = 0 := by
  unfold devTrace3 trace3
  exact Int.sub_self (3 * (m1 + m2 + m3))

theorem trace3_traceless_symm (d1 d2 : Int) : trace3 d1 d2 (-(d1 + d2)) = 0 := by
  unfold trace3
  exact Int.add_right_neg (d1 + d2)

theorem trace3_scale (k d1 d2 d3 : Int) :
    trace3 (k * d1) (k * d2) (k * d3) = k * trace3 d1 d2 d3 := by
  unfold trace3
  rw [<- Int.mul_add k d1 d2, <- Int.mul_add k (d1 + d2) d3]

theorem trace3_add (a1 a2 a3 b1 b2 b3 : Int) :
    trace3 (a1 + b1) (a2 + b2) (a3 + b3) = trace3 a1 a2 a3 + trace3 b1 b2 b3 := by
  unfold trace3
  have h4 : forall X Y U V : Int, (X + Y) + (U + V) = (X + U) + (Y + V) := by
    intro X Y U V
    rw [Int.add_assoc X Y (U + V), Int.add_comm Y (U + V), Int.add_assoc U V Y, Int.add_comm V Y]
    rw [<- Int.add_assoc X U (Y + V)]
  rw [h4 a1 b1 a2 b2, h4 (a1 + a2) (b1 + b2) a3 b3]

theorem frobSq2x2_nonneg (q11 q12 q22 : Int) : 0 <= frobSq2x2 q11 q12 q22 :=
  Int.add_nonneg (Int.add_nonneg (be_sq_nonneg q11) (Int.mul_nonneg (by decide : (0 : Int) <= 2) (be_sq_nonneg q12))) (be_sq_nonneg q22)

theorem frobSq2x2_traceless (q11 q12 : Int) :
    frobSq2x2 q11 q12 (-q11) = stressSymSq q11 q12 := by
  unfold frobSq2x2 stressSymSq
  rw [Int.neg_mul_neg]
  rw [Int.add_assoc (q11 * q11) (2 * (q12 * q12)) (q11 * q11)]
  rw [Int.add_comm (2 * (q12 * q12)) (q11 * q11), <- Int.add_assoc (q11 * q11) (q11 * q11) (2 * (q12 * q12))]
  rw [<- Int.two_mul (q11 * q11), <- Int.mul_add 2 (q11 * q11) (q12 * q12)]

theorem frobSq2x2_zero : frobSq2x2 0 0 0 = 0 := rfl

theorem frobSq2x2_diag_zero (q11 q22 : Int) :
    frobSq2x2 q11 0 q22 = q11 * q11 + q22 * q22 := by
  unfold frobSq2x2
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem frobSq2x2_scale (k q11 q12 q22 : Int) :
    frobSq2x2 (k * q11) (k * q12) (k * q22) = k * k * frobSq2x2 q11 q12 q22 := by
  unfold frobSq2x2
  have hf : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf q11, hf q12, hf q22]
  rw [<- Int.mul_assoc 2 (k * k) (q12 * q12), Int.mul_comm 2 (k * k), Int.mul_assoc (k * k) 2 (q12 * q12)]
  rw [<- Int.mul_add (k * k), <- Int.mul_add (k * k)]

theorem stressSymSq_nonneg (q11 q12 : Int) : 0 <= stressSymSq q11 q12 :=
  Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.add_nonneg (be_sq_nonneg q11) (be_sq_nonneg q12))

theorem stressSymSq_even (q11 q12 : Int) : stressSymSq (-q11) (-q12) = stressSymSq q11 q12 := by
  unfold stressSymSq
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem stressSymSq_comm (q11 q12 : Int) : stressSymSq q11 q12 = stressSymSq q12 q11 := by
  unfold stressSymSq
  rw [Int.add_comm (q11 * q11) (q12 * q12)]

theorem stressSymSq_scale (k q11 q12 : Int) :
    stressSymSq (k * q11) (k * q12) = k * k * stressSymSq q11 q12 := by
  rw [<- frobSq2x2_traceless, <- frobSq2x2_traceless, <- Int.mul_neg k q11, frobSq2x2_scale]

theorem corot_comm_trace_zero (wq11 wq22 : Int) : (wq11 + wq22) - (wq11 + wq22) = 0 :=
  Int.sub_self (wq11 + wq22)

theorem corot_skew_energy_orthog (q11 q12 w : Int) :
    q11 * (2 * w * q12) + q12 * (-(2 * w * q11)) + q12 * (-(2 * w * q11)) + (-q11) * (-(2 * w * q12)) = 0 := by
  have h1 : q11 * (2 * w * q12) = 2 * w * (q11 * q12) := by
    rw [<- Int.mul_assoc q11 (2 * w) q12, Int.mul_comm q11 (2 * w), Int.mul_assoc (2 * w) q11 q12]
  have h2 : q12 * (2 * w * q11) = 2 * w * (q11 * q12) := by
    rw [<- Int.mul_assoc q12 (2 * w) q11, Int.mul_comm q12 (2 * w), Int.mul_assoc (2 * w) q12 q11, Int.mul_comm q12 q11]
  rw [Int.mul_neg q12 (2 * w * q11), Int.neg_mul_neg, h1, h2]
  rw [Int.add_right_neg, Int.zero_add, Int.add_left_neg]

theorem corot_antisym_pair_cancel (a b : Int) : (a * b - a * b) + (b * a - b * a) = 0 := by
  rw [Int.sub_self, Int.sub_self, Int.add_zero]

theorem eigenvalue_sum_bound_symm (lam1 lam2 : Int) (h : lam1 + lam2 = 0) : lam2 = -lam1 := by
  have hs := Int.add_left_cancel (a := lam1) (b := lam2) (c := -lam1)
  exact hs (by rw [h, Int.add_right_neg])

theorem max_eig_sq_le_frob (lam1 lam2 : Int) (h : lam1 + lam2 = 0) :
    lam1 * lam1 + lam2 * lam2 = 2 * (lam1 * lam1) := by
  have hl : lam2 = -lam1 := eigenvalue_sum_bound_symm lam1 lam2 h
  rw [hl, Int.neg_mul_neg, Int.two_mul (lam1 * lam1)]

theorem tr_q2_pos_of_nonzero {q11 q12 q22 : Int} (h : 0 < q11 * q11) :
    0 < frobSq2x2 q11 q12 q22 := by
  unfold frobSq2x2
  have h1 : 0 <= 2 * (q12 * q12) := Int.mul_nonneg (by decide : (0 : Int) <= 2) (be_sq_nonneg q12)
  have h2 := Int.add_le_add_left h1 (q11 * q11)
  rw [Int.add_zero] at h2
  have h3 := Int.add_le_add_left (be_sq_nonneg q22) (q11 * q11 + 2 * (q12 * q12))
  rw [Int.add_zero] at h3
  exact Int.lt_of_lt_of_le h (Int.le_trans h2 h3)

end BerisEdwardsTracelessQ
