/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11360
  Alimoussa — Sentinel-1/2 Gated Residual Canopy Fusion & Loss Bounds
  (20 theorems, Init-only).
-/

namespace SentinelCanopyGatedFusion

def gatedZ (zs2 tAlpha gate vS1 : Int) : Int := zs2 + tAlpha * gate * vS1

def totalLoss2 (lMain lAux : Int) : Int := 2 * lMain + lAux

def tokenEmbed (weSp pe orb dir : Int) : Int := weSp + pe + orb + dir

theorem gatedZ_zero_alpha (zs2 gate vS1 : Int) : gatedZ zs2 0 gate vS1 = zs2 := by
  unfold gatedZ
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem gatedZ_zero_gate (zs2 tAlpha vS1 : Int) : gatedZ zs2 tAlpha 0 vS1 = zs2 := by
  unfold gatedZ
  rw [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem gatedZ_zero_s1 (zs2 tAlpha gate : Int) : gatedZ zs2 tAlpha gate 0 = zs2 := by
  unfold gatedZ
  rw [Int.mul_zero, Int.add_zero]

theorem gatedZ_mono_zs2 {z1 z2 tAlpha gate vS1 : Int} (hz : z1 <= z2) :
    gatedZ z1 tAlpha gate vS1 <= gatedZ z2 tAlpha gate vS1 :=
  Int.add_le_add_right hz _

theorem gatedZ_mono_vS1 {zs2 tAlpha gate v1 v2 : Int}
    (ha : 0 <= tAlpha) (hg : 0 <= gate) (hv : v1 <= v2) :
    gatedZ zs2 tAlpha gate v1 <= gatedZ zs2 tAlpha gate v2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hv (Int.mul_nonneg ha hg)) zs2

theorem gatedZ_ge_zs2 {zs2 tAlpha gate vS1 : Int}
    (ha : 0 <= tAlpha) (hg : 0 <= gate) (hv : 0 <= vS1) :
    zs2 <= gatedZ zs2 tAlpha gate vS1 := by
  unfold gatedZ
  have h := Int.add_le_add_left (Int.mul_nonneg (Int.mul_nonneg ha hg) hv) zs2
  rw [Int.add_zero] at h
  exact h

theorem gatedZ_add_s1 (zs2 tAlpha gate v1 v2 : Int) :
    gatedZ zs2 tAlpha gate (v1 + v2) = gatedZ zs2 tAlpha gate v1 + tAlpha * gate * v2 := by
  unfold gatedZ
  rw [Int.mul_add (tAlpha * gate) v1 v2, <- Int.add_assoc zs2 (tAlpha * gate * v1) (tAlpha * gate * v2)]

theorem totalLoss2_nonneg {lMain lAux : Int} (hm : 0 <= lMain) (ha : 0 <= lAux) :
    0 <= totalLoss2 lMain lAux :=
  Int.add_nonneg (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) hm) ha

theorem totalLoss2_ge_main {lMain lAux : Int} (ha : 0 <= lAux) :
    2 * lMain <= totalLoss2 lMain lAux := by
  unfold totalLoss2
  have h := Int.add_le_add_left ha (2 * lMain)
  rw [Int.add_zero] at h
  exact h

theorem totalLoss2_no_aux (lMain : Int) : totalLoss2 lMain 0 = 2 * lMain := Int.add_zero _

theorem totalLoss2_mono_main {m1 m2 lAux : Int} (hm : m1 <= m2) :
    totalLoss2 m1 lAux <= totalLoss2 m2 lAux :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hm (Int.le_of_lt (by decide : (0 : Int) < 2))) lAux

theorem totalLoss2_mono_aux {lMain a1 a2 : Int} (ha : a1 <= a2) :
    totalLoss2 lMain a1 <= totalLoss2 lMain a2 :=
  Int.add_le_add_left ha (2 * lMain)

theorem tokenEmbed_zero_all : tokenEmbed 0 0 0 0 = 0 := rfl

theorem tokenEmbed_optical_only (weSp : Int) : tokenEmbed weSp 0 0 0 = weSp := by
  unfold tokenEmbed
  rw [Int.add_zero, Int.add_zero, Int.add_zero]

theorem tokenEmbed_mono_dir {w p o d1 d2 : Int} (hd : d1 <= d2) :
    tokenEmbed w p o d1 <= tokenEmbed w p o d2 :=
  Int.add_le_add_left hd _

theorem tokenEmbed_mono_orb {w p o1 o2 d : Int} (ho : o1 <= o2) :
    tokenEmbed w p o1 d <= tokenEmbed w p o2 d :=
  Int.add_le_add_right (Int.add_le_add_left ho (w + p)) d

theorem gatedZ_sample_active : gatedZ 5 2 3 4 = 29 := rfl

theorem gatedZ_sample_zero : gatedZ 5 0 3 4 = 5 := rfl

theorem totalLoss2_sample : totalLoss2 10 3 = 23 := rfl

theorem tokenEmbed_sample : tokenEmbed 1 2 3 4 = 10 := rfl

end SentinelCanopyGatedFusion
