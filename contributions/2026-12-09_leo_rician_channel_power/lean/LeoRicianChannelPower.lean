/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11023
  Hanif et al. — LEO Satellite Rician Channel LoS/NLoS Power Conservation
  (20 theorems, Init-only).
-/

namespace LeoRicianChannelPower

def losPowNum (k g : Int) : Int := k * g

def nlosPowNum (g : Int) : Int := g

def totalPowNum (k g : Int) : Int := 2 * (losPowNum k g + nlosPowNum g)

def powDenom (k : Int) : Int := 2 * (1 + k)

theorem totalPowNum_factored (k g : Int) : totalPowNum k g = powDenom k * g := by
  unfold totalPowNum losPowNum nlosPowNum powDenom
  have hf : g + k * g = (1 + k) * g := by
    rw [Int.add_mul 1 k g, Int.one_mul g]
  rw [Int.add_comm (k * g) g, hf, Int.mul_assoc 2 (1 + k) g]

theorem los_eq_k_nlos (k g : Int) : losPowNum k g = k * nlosPowNum g := by
  unfold losPowNum nlosPowNum
  rfl

theorem los_rayleigh_zero (g : Int) : losPowNum 0 g = 0 := by
  unfold losPowNum
  exact Int.zero_mul g

theorem total_rayleigh (g : Int) : totalPowNum 0 g = 2 * g := by
  rw [totalPowNum_factored]
  unfold powDenom
  rw [Int.add_zero, Int.mul_one]

theorem powDenom_pos {k : Int} (hk : 0 <= k) : 0 < powDenom k := by
  unfold powDenom
  have h1k : 0 < 1 + k := Int.add_pos_of_pos_of_nonneg (by decide) hk
  exact Int.mul_pos (by decide) h1k

theorem powDenom_ge_two {k : Int} (hk : 0 <= k) : 2 <= powDenom k := by
  unfold powDenom
  have h1k : 1 <= 1 + k := by
    have h := Int.add_le_add_left hk 1
    rw [Int.add_zero] at h
    exact h
  have hm := Int.mul_le_mul_of_nonneg_left h1k (by decide : (0 : Int) <= 2)
  rw [Int.mul_one] at hm
  exact hm

theorem losPowNum_nonneg {k g : Int} (hk : 0 <= k) (hg : 0 <= g) : 0 <= losPowNum k g :=
  Int.mul_nonneg hk hg

theorem nlosPowNum_nonneg {g : Int} (hg : 0 <= g) : 0 <= nlosPowNum g := hg

theorem totalPowNum_nonneg {k g : Int} (hk : 0 <= k) (hg : 0 <= g) : 0 <= totalPowNum k g := by
  unfold totalPowNum
  exact Int.mul_nonneg (by decide) (Int.add_nonneg (losPowNum_nonneg hk hg) (nlosPowNum_nonneg hg))

theorem los_nlos_diff (k g : Int) : losPowNum k g - nlosPowNum g = (k - 1) * g := by
  unfold losPowNum nlosPowNum
  rw [Int.sub_mul k 1 g, Int.one_mul g]

theorem los_ge_nlos_of_k_ge_one {k g : Int} (hk : 1 <= k) (hg : 0 <= g) :
    nlosPowNum g <= losPowNum k g := by
  apply Int.le_of_sub_nonneg
  rw [los_nlos_diff]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hk) hg

theorem los_le_nlos_of_k_le_one {k g : Int} (hk : k <= 1) (hg : 0 <= g) :
    losPowNum k g <= nlosPowNum g := by
  unfold losPowNum nlosPowNum
  have h := Int.mul_le_mul_of_nonneg_right hk hg
  rw [Int.one_mul] at h
  exact h

theorem los_eq_nlos_unit (g : Int) : losPowNum 1 g = nlosPowNum g := by
  unfold losPowNum nlosPowNum
  exact Int.one_mul g

theorem two_los_le_total {k g : Int} (hg : 0 <= g) : 2 * losPowNum k g <= totalPowNum k g := by
  unfold totalPowNum
  have h : losPowNum k g <= losPowNum k g + nlosPowNum g := by
    have ha := Int.add_le_add_left (nlosPowNum_nonneg hg) (losPowNum k g)
    rw [Int.add_zero] at ha
    exact ha
  exact Int.mul_le_mul_of_nonneg_left h (by decide)

theorem two_nlos_le_total {k g : Int} (hk : 0 <= k) (hg : 0 <= g) :
    2 * nlosPowNum g <= totalPowNum k g := by
  unfold totalPowNum
  have h : nlosPowNum g <= losPowNum k g + nlosPowNum g := by
    have ha := Int.add_le_add_right (losPowNum_nonneg hk hg) (nlosPowNum g)
    rw [Int.zero_add] at ha
    exact ha
  exact Int.mul_le_mul_of_nonneg_left h (by decide)

theorem los_scale_g (c k g : Int) : losPowNum k (c * g) = c * losPowNum k g := by
  unfold losPowNum
  rw [<- Int.mul_assoc k c g, Int.mul_comm k c, Int.mul_assoc c k g]

theorem nlos_scale_g (c g : Int) : nlosPowNum (c * g) = c * nlosPowNum g := rfl

theorem total_scale_g (c k g : Int) : totalPowNum k (c * g) = c * totalPowNum k g := by
  rw [totalPowNum_factored, totalPowNum_factored]
  rw [<- Int.mul_assoc (powDenom k) c g, Int.mul_comm (powDenom k) c, Int.mul_assoc c (powDenom k) g]

theorem los_mono_k {k1 k2 g : Int} (hk : k1 <= k2) (hg : 0 <= g) :
    losPowNum k1 g <= losPowNum k2 g :=
  Int.mul_le_mul_of_nonneg_right hk hg

theorem total_mono_k {k1 k2 g : Int} (hk : k1 <= k2) (hg : 0 <= g) :
    totalPowNum k1 g <= totalPowNum k2 g := by
  unfold totalPowNum
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right (los_mono_k hk hg) (nlosPowNum g)) (by decide)

end LeoRicianChannelPower
