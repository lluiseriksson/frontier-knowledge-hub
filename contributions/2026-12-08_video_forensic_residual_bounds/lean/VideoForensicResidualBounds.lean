/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11557
  Azizpour, Nguyen & Stamm — Video Forensic Self-Descriptions Residuals
  (20 theorems, Init-only).
-/

namespace VideoForensicResidualBounds

def predErr (h f : Int) : Int := h - f

def totalRes (I f : Int) : Int := I - f

theorem vf_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem totalRes_eq_decomp (h sig f : Int) :
    totalRes (h + sig) f = predErr h f + sig := by
  unfold totalRes predErr
  rw [@Int.sub_eq_add_neg (h + sig) f, @Int.sub_eq_add_neg h f]
  rw [Int.add_assoc h sig (-f), Int.add_comm sig (-f), <- Int.add_assoc h (-f) sig]

theorem totalRes_perfect_predictor (h sig : Int) :
    totalRes (h + sig) h = sig := by
  unfold totalRes
  rw [Int.add_comm h sig, Int.add_sub_cancel]

theorem totalRes_noiseless (h f : Int) :
    totalRes (h + 0) f = predErr h f := by
  unfold totalRes predErr
  rw [Int.add_zero]

theorem predErr_exact (h : Int) : predErr h h = 0 := Int.sub_self h

theorem predErr_antisymm (h f : Int) : predErr h f = -(predErr f h) :=
  (Int.neg_sub f h).symm

theorem predErr_shift (h f c : Int) : predErr (h + c) (f + c) = predErr h f :=
  Int.add_sub_add_right h c f

theorem predErr_mono_h {h1 h2 f : Int} (h : h1 <= h2) :
    predErr h1 f <= predErr h2 f :=
  Int.sub_le_sub_right h f

theorem predErr_anti_f {h f1 f2 : Int} (h1 : f1 <= f2) :
    predErr h f2 <= predErr h f1 :=
  Int.sub_le_sub_left h1 h

theorem vf_quad_gap (eps sig : Int) :
    (eps + sig) * (eps + sig) + (eps - sig) * (eps - sig) = 2 * (eps * eps + sig * sig) := by
  rw [@Int.sub_eq_add_neg eps sig]
  rw [Int.add_mul eps sig (eps + sig), @Int.mul_add eps eps sig, @Int.mul_add sig eps sig]
  rw [Int.add_mul eps (-sig) (eps + -sig), @Int.mul_add eps eps (-sig), @Int.mul_add (-sig) eps (-sig)]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul sig sig, Int.neg_neg]
  have hse : sig * eps = eps * sig := Int.mul_comm sig eps
  rw [hse]
  have hadd : (eps * eps + eps * sig) + (eps * sig + sig * sig) = (eps * eps + sig * sig) + (eps * sig + eps * sig) := by
    rw [Int.add_assoc (eps * eps) (eps * sig) (eps * sig + sig * sig), <- Int.add_assoc (eps * sig) (eps * sig) (sig * sig)]
    rw [Int.add_comm (eps * sig + eps * sig) (sig * sig), <- Int.add_assoc (eps * eps) (sig * sig) (eps * sig + eps * sig)]
  have hsub : (eps * eps + -(eps * sig)) + (-(eps * sig) + sig * sig) = (eps * eps + sig * sig) + (-(eps * sig) + -(eps * sig)) := by
    rw [Int.add_assoc (eps * eps) (-(eps * sig)) (-(eps * sig) + sig * sig), <- Int.add_assoc (-(eps * sig)) (-(eps * sig)) (sig * sig)]
    rw [Int.add_comm (-(eps * sig) + -(eps * sig)) (sig * sig), <- Int.add_assoc (eps * eps) (sig * sig) (-(eps * sig) + -(eps * sig))]
  rw [hadd, hsub, Int.add_assoc (eps * eps + sig * sig) (eps * sig + eps * sig)]
  rw [Int.add_comm (eps * eps + sig * sig) (-(eps * sig) + -(eps * sig))]
  rw [<- Int.add_assoc (eps * sig + eps * sig) (-(eps * sig) + -(eps * sig)) (eps * eps + sig * sig)]
  rw [<- @Int.neg_add (eps * sig) (eps * sig), Int.add_right_neg, Int.zero_add, <- Int.two_mul (eps * eps + sig * sig)]

theorem res_energy_le_double (eps sig : Int) :
    (eps + sig) * (eps + sig) <= 2 * (eps * eps + sig * sig) := by
  have hnn : 0 <= (eps - sig) * (eps - sig) := vf_sq_nonneg _
  have h := Int.add_le_add_left hnn ((eps + sig) * (eps + sig))
  rw [Int.add_zero, vf_quad_gap] at h
  exact h

theorem totalRes_sq_nonneg (I f : Int) : 0 <= totalRes I f * totalRes I f :=
  vf_sq_nonneg _

theorem totalRes_zero_all (x : Int) : totalRes x x = 0 := Int.sub_self x

theorem totalRes_mono_I {i1 i2 f : Int} (h : i1 <= i2) :
    totalRes i1 f <= totalRes i2 f :=
  Int.sub_le_sub_right h f

theorem totalRes_anti_f {I f1 f2 : Int} (h : f1 <= f2) :
    totalRes I f2 <= totalRes I f1 :=
  Int.sub_le_sub_left h I

theorem totalRes_cancel_noise (h sig f : Int) :
    totalRes (h + sig) f - sig = predErr h f := by
  rw [totalRes_eq_decomp, Int.add_sub_cancel]

theorem totalRes_diff_noise (h sig1 sig2 f : Int) :
    totalRes (h + sig1) f - totalRes (h + sig2) f = sig1 - sig2 := by
  rw [totalRes_eq_decomp, totalRes_eq_decomp]
  rw [Int.add_comm (predErr h f) sig1, Int.add_comm (predErr h f) sig2]
  exact Int.add_sub_add_right sig1 (predErr h f) sig2

theorem predErr_sample : predErr 10 7 = 3 := rfl

theorem totalRes_sample : totalRes 12 7 = 5 := rfl

theorem res_energy_sample : (3 + 2) * (3 + 2) <= 2 * (3 * 3 + 2 * 2) := by decide

end VideoForensicResidualBounds
