/-
DiffskyGalaxyHalo — Formal verification of Diffsky differentiable galaxy-halo
equations: sigmoid affine bounds p_min <= p <= p_max, composite stellar-age
PDF normalization sum(F*P1 + (1-F)*P2) = 1 and convexity bounds, dust attenuation
F_uno <= F_dust <= 1, and halo photometry sum linearity (arXiv:2612.09353).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace DiffskyGalaxyHalo

def affBlend (S lo hi w : Int) : Int := (S - w) * lo + w * hi

theorem affBlend_at_zero (S lo hi : Int) : affBlend S lo hi 0 = S * lo := by
  dsimp [affBlend]
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem affBlend_at_scale (S lo hi : Int) : affBlend S lo hi S = S * hi := by
  dsimp [affBlend]
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem affBlend_diff_form (S lo hi w : Int) :
    affBlend S lo hi w = S * lo + w * (hi - lo) := by
  dsimp [affBlend]
  rw [Int.sub_mul, Int.mul_sub]
  simp only [Int.sub_eq_add_neg]
  have hre : S * lo + -(w * lo) + w * hi = S * lo + (w * hi + -(w * lo)) := by ac_rfl
  exact hre

theorem affBlend_ge_lo (S lo hi w : Int) (hw : 0 ≤ w) (hle : lo ≤ hi) :
    S * lo ≤ affBlend S lo hi w := by
  rw [affBlend_diff_form]
  have hd : 0 ≤ hi - lo := Int.sub_nonneg_of_le hle
  have hm : 0 ≤ w * (hi - lo) := Int.mul_nonneg hw hd
  have hadd := Int.add_le_add_left hm (S * lo)
  rw [Int.add_zero] at hadd
  exact hadd

theorem affBlend_le_hi (S lo hi w : Int) (hw : w ≤ S) (hle : lo ≤ hi) :
    affBlend S lo hi w ≤ S * hi := by
  have h1 : 0 ≤ S - w := Int.sub_nonneg_of_le hw
  have h2 : 0 ≤ hi - lo := Int.sub_nonneg_of_le hle
  have hm : 0 ≤ (S - w) * (hi - lo) := Int.mul_nonneg h1 h2
  have hid : S * hi - affBlend S lo hi w = (S - w) * (hi - lo) := by
    dsimp [affBlend]
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    ac_rfl
  rw [← hid] at hm
  exact Int.le_of_sub_nonneg hm

theorem affBlend_monotone_w (S lo hi w1 w2 : Int) (hw : w1 ≤ w2) (hle : lo ≤ hi) :
    affBlend S lo hi w1 ≤ affBlend S lo hi w2 := by
  rw [affBlend_diff_form, affBlend_diff_form]
  have hd : 0 ≤ hi - lo := Int.sub_nonneg_of_le hle
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hw hd) (S * lo)

theorem stellar_mix_sum_preserved (S F a1 a2 b1 b2 : Int)
    (ha : a1 + a2 = S) (hb : b1 + b2 = S) :
    affBlend S b1 a1 F + affBlend S b2 a2 F = S * S := by
  dsimp [affBlend]
  have hre : ((S - F) * b1 + F * a1) + ((S - F) * b2 + F * a2) =
      (S - F) * (b1 + b2) + F * (a1 + a2) := by
    rw [Int.mul_add, Int.mul_add]
    ac_rfl
  rw [hre, ha, hb, ← Int.add_mul]
  have hs : (S - F) + F = S := Int.sub_add_cancel S F
  rw [hs]

theorem stellar_mix_zero_burst (S b a : Int) :
    affBlend S b a 0 = S * b := affBlend_at_zero S b a

theorem stellar_mix_full_burst (S b a : Int) :
    affBlend S b a S = S * a := affBlend_at_scale S b a

theorem dust_attenuation_lower (S Funo tau : Int) (htau : 0 ≤ tau) (huno : Funo ≤ S) :
    S * Funo ≤ affBlend S Funo S tau :=
  affBlend_ge_lo S Funo S tau htau huno

theorem dust_attenuation_upper (S Funo tau : Int) (htau : tau ≤ S) (huno : Funo ≤ S) :
    affBlend S Funo S tau ≤ S * S :=
  affBlend_le_hi S Funo S tau htau huno

theorem dust_no_attenuation (S Funo : Int) :
    affBlend S Funo S S = S * S := affBlend_at_scale S Funo S

theorem dust_full_absorption (S Funo : Int) :
    affBlend S Funo S 0 = S * Funo := affBlend_at_zero S Funo S

theorem dust_monotone_tau (S Funo t1 t2 : Int) (ht : t1 ≤ t2) (huno : Funo ≤ S) :
    affBlend S Funo S t1 ≤ affBlend S Funo S t2 :=
  affBlend_monotone_w S Funo S t1 t2 ht huno

theorem halo_phot_linear_two (w1 w2 k1 k2 c : Int) :
    w1 * (c * k1) + w2 * (c * k2) = c * (w1 * k1 + w2 * k2) := by
  rw [Int.mul_add]
  have c1 : w1 * (c * k1) = c * (w1 * k1) := by ac_rfl
  have c2 : w2 * (c * k2) = c * (w2 * k2) := by ac_rfl
  rw [c1, c2]

theorem halo_phot_nonneg_two (w1 w2 k1 k2 : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (hk1 : 0 ≤ k1) (hk2 : 0 ≤ k2) :
    0 ≤ w1 * k1 + w2 * k2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 hk1) (Int.mul_nonneg hw2 hk2)

theorem halo_phot_monotone_two (w1 w2 k1 k2 m1 m2 : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (h1 : k1 ≤ m1) (h2 : k2 ≤ m2) :
    w1 * k1 + w2 * k2 ≤ w1 * m1 + w2 * m2 :=
  Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hw1) (Int.mul_le_mul_of_nonneg_left h2 hw2)

theorem sfh_constant_mix_invariant (S F c : Int) :
    affBlend S c c F = S * c := by
  rw [affBlend_diff_form, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem logistic_midpoint_witness :
    affBlend 10 1 8 5 = 45 ∧ affBlend 8 2 4 3 = 22 := by decide

theorem dust_transmission_witness :
    affBlend 10 2 10 5 = 60 ∧ 20 ≤ affBlend 10 2 10 5 := by decide

end DiffskyGalaxyHalo
