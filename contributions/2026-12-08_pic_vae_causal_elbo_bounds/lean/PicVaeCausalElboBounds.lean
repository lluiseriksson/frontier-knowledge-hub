/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11664
  Shreekumar & Brunswicker — PIC-VAE Physics-Informed Causal ELBO
  (20 theorems, Init-only).
-/

namespace PicVaeCausalElboBounds

def elboTotal (recon kl : Int) : Int := recon + kl

def flowDet2 (d1 d2 : Int) : Int := d1 * d2

def triDet3 (a b c : Int) : Int := a * b * c

theorem elboTotal_ge_recon {recon kl : Int} (hkl : 0 <= kl) :
    recon <= elboTotal recon kl := by
  unfold elboTotal
  have h := Int.add_le_add_left hkl recon
  rw [Int.add_zero] at h
  exact h

theorem elboTotal_ge_kl {recon kl : Int} (hrec : 0 <= recon) :
    kl <= elboTotal recon kl := by
  unfold elboTotal
  have h := Int.add_le_add_right hrec kl
  rw [Int.zero_add] at h
  exact h

theorem elboTotal_nonneg {recon kl : Int} (hr : 0 <= recon) (hk : 0 <= kl) :
    0 <= elboTotal recon kl :=
  Int.add_nonneg hr hk

theorem elboTotal_exact_posterior (recon : Int) :
    elboTotal recon 0 = recon := Int.add_zero recon

theorem elboTotal_mono_recon {r1 r2 kl : Int} (h : r1 <= r2) :
    elboTotal r1 kl <= elboTotal r2 kl :=
  Int.add_le_add_right h kl

theorem elboTotal_mono_kl {recon k1 k2 : Int} (h : k1 <= k2) :
    elboTotal recon k1 <= elboTotal recon k2 :=
  Int.add_le_add_left h recon

theorem elboTotal_comm (a b : Int) : elboTotal a b = elboTotal b a :=
  Int.add_comm a b

theorem flowDet2_comm (d1 d2 : Int) : flowDet2 d1 d2 = flowDet2 d2 d1 :=
  Int.mul_comm d1 d2

theorem flowDet2_unit (d : Int) : flowDet2 1 d = d := Int.one_mul d

theorem flowDet2_nonneg {d1 d2 : Int} (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= flowDet2 d1 d2 :=
  Int.mul_nonneg h1 h2

theorem flowDet2_pos {d1 d2 : Int} (h1 : 0 < d1) (h2 : 0 < d2) :
    0 < flowDet2 d1 d2 :=
  Int.mul_pos h1 h2

theorem flowDet2_mono {d1a d1b d2a d2b : Int}
    (ha : 0 <= d1a) (hb : 0 <= d2b) (h1 : d1a <= d1b) (h2 : d2a <= d2b) :
    flowDet2 d1a d2a <= flowDet2 d1b d2b := by
  unfold flowDet2
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_left h2 ha) (Int.mul_le_mul_of_nonneg_right h1 hb)

theorem triDet3_eq_flow_step (a b c : Int) :
    triDet3 a b c = flowDet2 a b * c := rfl

theorem triDet3_unit_all : triDet3 1 1 1 = 1 := rfl

theorem triDet3_zero_mid (a c : Int) : triDet3 a 0 c = 0 := by
  unfold triDet3
  rw [Int.mul_zero, Int.zero_mul]

theorem triDet3_nonneg {a b c : Int} (ha : 0 <= a) (hb : 0 <= b) (hc : 0 <= c) :
    0 <= triDet3 a b c :=
  Int.mul_nonneg (Int.mul_nonneg ha hb) hc

theorem kl_sq_diff_nonneg (q p : Int) : 0 <= (q - p) * (q - p) := by
  cases (inferInstance : Decidable (0 <= q - p)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -(q - p) := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-(q - p)) * (-(q - p)) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem elboTotal_sample : elboTotal 15 3 = 18 := rfl

theorem flowDet2_sample : flowDet2 2 3 = 6 := rfl

theorem triDet3_sample : triDet3 2 3 5 = 30 := rfl

end PicVaeCausalElboBounds
