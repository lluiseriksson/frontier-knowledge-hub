/-
  arXiv:2612.10886 — BdG Nambu Trace Zero & Wide-Band Landauer-Büttiker Transmission Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NambuBdgTraceSelfEnergy

def nambuTrace (huu hdd : Int) : Int := (huu + (-hdd)) + (hdd + (-huu))

def bdgSq (eps delta : Int) : Int := eps * eps + delta * delta

def transNum (gL gR : Int) : Int := 4 * gL * gR

def transDen (w eps gL gR : Int) : Int := (w - eps) * (w - eps) + (gL + gR) * (gL + gR)

def gammaSum (gL gR : Int) : Int := gL + gR

theorem nb_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem nambuTrace_zero (huu hdd : Int) : nambuTrace huu hdd = 0 := by
  unfold nambuTrace
  rw [Int.add_assoc huu (-hdd) (hdd + -huu), <- Int.add_assoc (-hdd) hdd (-huu)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem bdgSq_nonneg (eps delta : Int) : 0 <= bdgSq eps delta :=
  Int.add_nonneg (nb_sq_nonneg eps) (nb_sq_nonneg delta)

theorem bdgSq_ge_gap (eps delta : Int) : delta * delta <= bdgSq eps delta := by
  unfold bdgSq
  have h := Int.add_le_add_right (nb_sq_nonneg eps) (delta * delta)
  rw [Int.zero_add] at h
  exact h

theorem bdgSq_at_fermi (delta : Int) : bdgSq 0 delta = delta * delta := by
  unfold bdgSq
  rw [Int.zero_mul, Int.zero_add]

theorem bdgSq_normal_state (eps : Int) : bdgSq eps 0 = eps * eps := by
  unfold bdgSq
  rw [Int.mul_zero, Int.add_zero]

theorem bdgSq_even (eps delta : Int) : bdgSq (-eps) (-delta) = bdgSq eps delta := by
  unfold bdgSq
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem bdgSq_comm (eps delta : Int) : bdgSq delta eps = bdgSq eps delta :=
  Int.add_comm (delta * delta) (eps * eps)

theorem transNum_le_sumSq (gL gR : Int) : transNum gL gR <= (gL + gR) * (gL + gR) := by
  unfold transNum
  have hsq := nb_sq_nonneg (gL - gR)
  -- (gL + gR)^2 - 4*gL*gR = (gL - gR)^2!
  have hid : (gL + gR) * (gL + gR) - 4 * gL * gR = (gL - gR) * (gL - gR) := by
    have hadd : (gL + gR) * (gL + gR) = gL * gL + gR * gR + 2 * (gL * gR) := by
      rw [Int.add_mul gL gR (gL + gR), Int.mul_add gL gL gR, Int.mul_add gR gL gR, Int.mul_comm gR gL]
      rw [Int.add_assoc (gL * gL) (gL * gR) (gL * gR + gR * gR), <- Int.add_assoc (gL * gR) (gL * gR) (gR * gR)]
      rw [<- Int.two_mul (gL * gR), Int.add_comm (2 * (gL * gR)) (gR * gR), <- Int.add_assoc (gL * gL) (gR * gR) (2 * (gL * gR))]
    have hsub : (gL - gR) * (gL - gR) = gL * gL + gR * gR - 2 * (gL * gR) := by
      rw [Int.sub_mul gL gR (gL - gR), Int.mul_sub gL gL gR, Int.mul_sub gR gL gR, Int.mul_comm gR gL]
      rw [@Int.sub_eq_add_neg (gL * gL) (gL * gR), @Int.sub_eq_add_neg (gL * gR) (gR * gR)]
      rw [@Int.sub_eq_add_neg (gL * gL + -(gL * gR)) (gL * gR + -(gR * gR)), @Int.neg_add (gL * gR) (-(gR * gR)), Int.neg_neg]
      rw [Int.add_assoc (gL * gL) (-(gL * gR)) (-(gL * gR) + gR * gR), <- Int.add_assoc (-(gL * gR)) (-(gL * gR)) (gR * gR)]
      rw [Int.add_comm (-(gL * gR) + -(gL * gR)) (gR * gR), <- Int.add_assoc (gL * gL) (gR * gR) (-(gL * gR) + -(gL * gR))]
      rw [<- @Int.neg_add (gL * gR) (gL * gR), <- Int.two_mul (gL * gR), <- @Int.sub_eq_add_neg (gL * gL + gR * gR) (2 * (gL * gR))]
    have h4 : 4 * gL * gR = 2 * (gL * gR) + 2 * (gL * gR) := by
      have hf : (4 : Int) = 2 + 2 := rfl
      rw [Int.mul_assoc 4 gL gR, hf, Int.add_mul 2 2 (gL * gR)]
    rw [hadd, hsub, h4]
    rw [@Int.sub_eq_add_neg (gL * gL + gR * gR + 2 * (gL * gR)) (2 * (gL * gR) + 2 * (gL * gR))]
    rw [@Int.neg_add (2 * (gL * gR)) (2 * (gL * gR))]
    rw [Int.add_assoc (gL * gL + gR * gR) (2 * (gL * gR)) (-(2 * (gL * gR)) + -(2 * (gL * gR)))]
    rw [<- Int.add_assoc (2 * (gL * gR)) (-(2 * (gL * gR))) (-(2 * (gL * gR))), Int.add_right_neg, Int.zero_add]
    rw [<- @Int.sub_eq_add_neg (gL * gL + gR * gR) (2 * (gL * gR))]
  apply Int.le_of_sub_nonneg
  rw [hid]
  exact hsq

theorem transNum_le_den (w eps gL gR : Int) : transNum gL gR <= transDen w eps gL gR := by
  unfold transDen
  have h1 := transNum_le_sumSq gL gR
  have h2 := Int.add_le_add_right (nb_sq_nonneg (w - eps)) ((gL + gR) * (gL + gR))
  rw [Int.zero_add] at h2
  exact Int.le_trans h1 h2

theorem transNum_nonneg {gL gR : Int} (hl : 0 <= gL) (hr : 0 <= gR) : 0 <= transNum gL gR :=
  Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 4) hl) hr

theorem transNum_symm (gL gR : Int) : transNum gR gL = transNum gL gR := by
  unfold transNum
  rw [Int.mul_assoc 4 gR gL, Int.mul_comm gR gL, <- Int.mul_assoc 4 gL gR]

theorem transDen_symm_coupling (w eps gL gR : Int) :
    transDen w eps gR gL = transDen w eps gL gR := by
  unfold transDen
  rw [Int.add_comm gR gL]

theorem transDen_at_res (eps gL gR : Int) :
    transDen eps eps gL gR = (gL + gR) * (gL + gR) := by
  unfold transDen
  rw [Int.sub_self, Int.mul_zero, Int.zero_add]

theorem transDen_symm_bias (w eps gL gR : Int) :
    transDen eps w gL gR = transDen w eps gL gR := by
  unfold transDen
  have hs : eps - w = -(w - eps) := by
    rw [@Int.sub_eq_add_neg eps w, @Int.sub_eq_add_neg w eps, @Int.neg_add w (-eps), Int.neg_neg]
    rw [Int.add_comm (-w) eps]
  rw [hs, Int.neg_mul_neg]

theorem transDen_balanced_res (eps g : Int) :
    transNum g g = transDen eps eps g g := by
  unfold transNum
  rw [transDen_at_res, <- Int.two_mul g]
  have h : (2 * g) * (2 * g) = 4 * g * g := by
    have h4 : (4 : Int) = 2 * 2 := rfl
    rw [Int.mul_assoc 2 g (2 * g), Int.mul_comm g (2 * g), Int.mul_assoc 2 g g, <- Int.mul_assoc 2 2 (g * g), <- h4, <- Int.mul_assoc 4 g g]
  exact h.symm

theorem transDen_pos {w eps gL gR : Int} (hl : 0 < gL) (hr : 0 <= gR) :
    0 < transDen w eps gL gR := by
  unfold transDen
  have hg : 0 < gL + gR := Int.lt_of_lt_of_le hl (by
    have h := Int.add_le_add_left hr gL
    rw [Int.add_zero] at h
    exact h)
  exact Int.lt_of_lt_of_le (Int.mul_pos hg hg) (by
    have h := Int.add_le_add_right (nb_sq_nonneg (w - eps)) ((gL + gR) * (gL + gR))
    rw [Int.zero_add] at h
    exact h)

theorem gammaSum_ge_left {gL gR : Int} (hr : 0 <= gR) : gL <= gammaSum gL gR := by
  unfold gammaSum
  have h := Int.add_le_add_left hr gL
  rw [Int.add_zero] at h
  exact h

theorem gammaSum_ge_right {gL gR : Int} (hl : 0 <= gL) : gR <= gammaSum gL gR := by
  unfold gammaSum
  have h := Int.add_le_add_right hl gR
  rw [Int.zero_add] at h
  exact h

theorem gammaSum_comm (gL gR : Int) : gammaSum gR gL = gammaSum gL gR := Int.add_comm gR gL

end NambuBdgTraceSelfEnergy
