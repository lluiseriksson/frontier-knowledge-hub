/-
  arXiv:2612.10805 — PhoST-Field Separable Attenuation Envelope & Poisson Rate Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PhostAttenuationEnvelope

def effField (aAtten bBleach fFluor : Int) : Int := aAtten * bBleach * fFluor

def sliceTime (tBase deltaZ : Int) : Int := tBase + deltaZ

def attenDefect (scale aAtten : Int) : Int := scale - aAtten

def sliceRateSum2 (r1 r2 : Int) : Int := r1 + r2

theorem effField_nonneg {a b f : Int} (ha : 0 <= a) (hb : 0 <= b) (hf : 0 <= f) :
    0 <= effField a b f :=
  Int.mul_nonneg (Int.mul_nonneg ha hb) hf

theorem effField_zero_fluor (a b : Int) : effField a b 0 = 0 := Int.mul_zero (a * b)

theorem effField_unattenuated (f : Int) : effField 1 1 f = f := by
  unfold effField
  rw [Int.one_mul, Int.one_mul]

theorem effField_le_fluor {a b f : Int} (_ha0 : 0 <= a) (ha1 : a <= 1) (hb0 : 0 <= b) (hb1 : b <= 1) (hf : 0 <= f) :
    effField a b f <= f := by
  unfold effField
  have hab : a * b <= 1 := by
    have h1 := Int.mul_le_mul ha1 hb1 hb0 (by decide : (0 : Int) <= 1)
    rw [Int.one_mul] at h1
    exact h1
  have hm := Int.mul_le_mul_of_nonneg_right hab hf
  rw [Int.one_mul] at hm
  exact hm

theorem effField_mono_a {a1 a2 b f : Int} (hb : 0 <= b) (hf : 0 <= f) (ha : a1 <= a2) :
    effField a1 b f <= effField a2 b f :=
  Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right ha hb) hf

theorem effField_mono_b {a b1 b2 f : Int} (ha : 0 <= a) (hf : 0 <= f) (hb : b1 <= b2) :
    effField a b1 f <= effField a b2 f :=
  Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hb ha) hf

theorem effField_mono_f {a b f1 f2 : Int} (ha : 0 <= a) (hb : 0 <= b) (hf : f1 <= f2) :
    effField a b f1 <= effField a b f2 :=
  Int.mul_le_mul_of_nonneg_left hf (Int.mul_nonneg ha hb)

theorem effField_scale_f (k a b f : Int) : effField a b (k * f) = k * effField a b f := by
  unfold effField
  rw [<- Int.mul_assoc (a * b) k f, Int.mul_comm (a * b) k, Int.mul_assoc k (a * b) f]

theorem effField_comm_atten (a b f : Int) : effField a b f = effField b a f := by
  unfold effField
  rw [Int.mul_comm a b]

theorem sliceTime_ge_base {tBase deltaZ : Int} (hd : 0 <= deltaZ) : tBase <= sliceTime tBase deltaZ := by
  unfold sliceTime
  have h := Int.add_le_add_left hd tBase
  rw [Int.add_zero] at h
  exact h

theorem sliceTime_mono_delta {tBase d1 d2 : Int} (hd : d1 <= d2) :
    sliceTime tBase d1 <= sliceTime tBase d2 := Int.add_le_add_left hd tBase

theorem sliceTime_mono_base {t1 t2 deltaZ : Int} (ht : t1 <= t2) :
    sliceTime t1 deltaZ <= sliceTime t2 deltaZ := Int.add_le_add_right ht deltaZ

theorem sliceTime_zero_delta (tBase : Int) : sliceTime tBase 0 = tBase := Int.add_zero tBase

theorem attenDefect_nonneg {scale aAtten : Int} (h : aAtten <= scale) : 0 <= attenDefect scale aAtten :=
  Int.sub_nonneg_of_le h

theorem attenDefect_zero_init (scale : Int) : attenDefect scale scale = 0 := Int.sub_self scale

theorem attenDefect_anti_atten {scale a1 a2 : Int} (ha : a1 <= a2) :
    attenDefect scale a2 <= attenDefect scale a1 := by
  unfold attenDefect
  rw [@Int.sub_eq_add_neg scale a2, @Int.sub_eq_add_neg scale a1]
  exact Int.add_le_add_left (Int.neg_le_neg ha) scale

theorem sliceRateSum2_nonneg {r1 r2 : Int} (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= sliceRateSum2 r1 r2 := Int.add_nonneg h1 h2

theorem sliceRateSum2_comm (r1 r2 : Int) : sliceRateSum2 r1 r2 = sliceRateSum2 r2 r1 :=
  Int.add_comm r1 r2

theorem sliceRateSum2_ge_first {r1 r2 : Int} (h2 : 0 <= r2) : r1 <= sliceRateSum2 r1 r2 := by
  unfold sliceRateSum2
  have h := Int.add_le_add_left h2 r1
  rw [Int.add_zero] at h
  exact h

theorem sliceRateSum2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    sliceRateSum2 a1 b1 <= sliceRateSum2 a2 b2 := Int.add_le_add ha hb

end PhostAttenuationEnvelope
