/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11484
  MiniMax Team — MSA-v2 Attention Arithmetic Intensity & IO Scaling
  (20 theorems, Init-only).
-/

namespace MinimaxMsaArithmeticIntensity

def nExp (hq n k bk : Nat) : Nat := hq * n * k * bk

def fMma (hq n k bk dk dv : Nat) : Nat := 2 * nExp hq n k bk * dk + 2 * nExp hq n k bk * dv

def ioCost (hq hkv n k bk sQ sO sKV : Nat) : Nat := hq * n * (sQ + sO) + hkv * n * k * bk * sKV

theorem fMma_factor (hq n k bk dk dv : Nat) :
    fMma hq n k bk dk dv = 2 * nExp hq n k bk * (dk + dv) := by
  unfold fMma
  exact (Nat.mul_add (2 * nExp hq n k bk) dk dv).symm

theorem fMma_symm_dims (hq n k bk dk dv : Nat) :
    fMma hq n k bk dk dv = fMma hq n k bk dv dk := by
  unfold fMma
  exact Nat.add_comm _ _

theorem fMma_zero_k (hq n bk dk dv : Nat) : fMma hq n 0 bk dk dv = 0 := by
  unfold fMma nExp
  rw [Nat.mul_zero, Nat.zero_mul, Nat.mul_zero, Nat.zero_mul, Nat.zero_mul, Nat.zero_add]

theorem fMma_pos {hq n k bk dk dv : Nat}
    (h1 : 0 < hq) (h2 : 0 < n) (h3 : 0 < k) (h4 : 0 < bk) (h5 : 0 < dk + dv) :
    0 < fMma hq n k bk dk dv := by
  rw [fMma_factor]
  have he : 0 < nExp hq n k bk := Nat.mul_pos (Nat.mul_pos (Nat.mul_pos h1 h2) h3) h4
  exact Nat.mul_pos (Nat.mul_pos (by decide) he) h5

theorem fMma_mono_k {hq n k1 k2 bk dk dv : Nat} (h : k1 <= k2) :
    fMma hq n k1 bk dk dv <= fMma hq n k2 bk dk dv := by
  rw [fMma_factor, fMma_factor]
  have he : nExp hq n k1 bk <= nExp hq n k2 bk :=
    Nat.mul_le_mul_right bk (Nat.mul_le_mul_left (hq * n) h)
  exact Nat.mul_le_mul_right (dk + dv) (Nat.mul_le_mul_left 2 he)

theorem fMma_mono_dk {hq n k bk d1 d2 dv : Nat} (h : d1 <= d2) :
    fMma hq n k bk d1 dv <= fMma hq n k bk d2 dv := by
  rw [fMma_factor, fMma_factor]
  exact Nat.mul_le_mul_left _ (Nat.add_le_add_right h dv)

theorem nExp_gqa (g hkv n k bk : Nat) : nExp (g * hkv) n k bk = g * nExp hkv n k bk := by
  unfold nExp
  rw [Nat.mul_assoc g hkv n, Nat.mul_assoc g (hkv * n) k, Nat.mul_assoc g (hkv * n * k) bk]

theorem ioCost_kv_lb (hq hkv n k bk sQ sO sKV : Nat) :
    hkv * n * k * bk * sKV <= ioCost hq hkv n k bk sQ sO sKV :=
  Nat.le_add_left _ _

theorem ioCost_qo_lb (hq hkv n k bk sQ sO sKV : Nat) :
    hq * n * (sQ + sO) <= ioCost hq hkv n k bk sQ sO sKV :=
  Nat.le_add_right _ _

theorem ioCost_mono_sKV {hq hkv n k bk sQ sO a b : Nat} (h : a <= b) :
    ioCost hq hkv n k bk sQ sO a <= ioCost hq hkv n k bk sQ sO b :=
  Nat.add_le_add_left (Nat.mul_le_mul_left _ h) _

theorem ioCost_mono_k {hq hkv n k1 k2 bk sQ sO sKV : Nat} (h : k1 <= k2) :
    ioCost hq hkv n k1 bk sQ sO sKV <= ioCost hq hkv n k2 bk sQ sO sKV :=
  Nat.add_le_add_left (Nat.mul_le_mul_right sKV (Nat.mul_le_mul_right bk (Nat.mul_le_mul_left (hkv * n) h))) _

theorem fMma_le_gqa_cap (g hkv n k bk dk dv sQ sO sKV : Nat) (hs : 1 <= sKV) :
    fMma (g * hkv) n k bk dk dv * sKV <=
      2 * g * (dk + dv) * (ioCost (g * hkv) hkv n k bk sQ sO sKV) := by
  have h1 : fMma (g * hkv) n k bk dk dv * sKV
      <= (2 * g * (dk + dv)) * (hkv * n * k * bk * sKV) := by
    rw [fMma_factor, nExp_gqa]
    have hmul : (2 * (g * nExp hkv n k bk) * (dk + dv)) * sKV
        = (2 * g * (dk + dv)) * (hkv * n * k * bk * sKV) := by
      unfold nExp
      rw [<- Nat.mul_assoc 2 g (hkv * n * k * bk), Nat.mul_assoc (2 * g) (hkv * n * k * bk) (dk + dv)]
      rw [Nat.mul_comm (hkv * n * k * bk) (dk + dv), <- Nat.mul_assoc (2 * g) (dk + dv) (hkv * n * k * bk)]
      exact Nat.mul_assoc (2 * g * (dk + dv)) (hkv * n * k * bk) sKV
    rw [hmul]
    exact Nat.le_refl _
  have _ := hs
  exact Nat.le_trans h1 (Nat.mul_le_mul_left (2 * g * (dk + dv)) (ioCost_kv_lb (g * hkv) hkv n k bk sQ sO sKV))

theorem nExp_zero_n (hq k bk : Nat) : nExp hq 0 k bk = 0 := by
  unfold nExp
  rw [Nat.mul_zero, Nat.zero_mul, Nat.zero_mul]

theorem nExp_mono_bk {hq n k b1 b2 : Nat} (h : b1 <= b2) :
    nExp hq n k b1 <= nExp hq n k b2 :=
  Nat.mul_le_mul_left (hq * n * k) h

theorem ioCost_zero_n (hq hkv k bk sQ sO sKV : Nat) :
    ioCost hq hkv 0 k bk sQ sO sKV = 0 := by
  unfold ioCost
  rw [Nat.mul_zero, Nat.zero_mul, Nat.mul_zero, Nat.zero_mul, Nat.zero_mul, Nat.zero_mul, Nat.add_zero]

theorem fMma_at_dk_dv (hq n k bk d : Nat) :
    fMma hq n k bk d d = 4 * nExp hq n k bk * d := by
  rw [fMma_factor, <- Nat.two_mul d, <- Nat.mul_assoc (2 * nExp hq n k bk) 2 d]
  rw [Nat.mul_comm (2 * nExp hq n k bk) 2, <- Nat.mul_assoc 2 2 (nExp hq n k bk)]

theorem nExp_sample : nExp 8 4 2 3 = 192 := rfl

theorem fMma_sample : fMma 1 1 2 3 4 5 = 108 := rfl

theorem ioCost_sample : ioCost 4 2 10 2 3 1 1 2 = 320 := rfl

theorem fMma_double_dim_sample : fMma 2 2 1 1 4 4 = 64 := rfl

end MinimaxMsaArithmeticIntensity
