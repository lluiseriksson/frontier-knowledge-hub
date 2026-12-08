/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11204
  Zhang et al. — World-Model Free-Bits KL Hinge & Composite Expert Distillation Loss
  (20 theorems, Init-only).
-/

namespace WorldModelKlFreebitsHinge

def klFreeBits (kl kappa : Int) : Int := if kl <= kappa then kappa else kl

def compositeLoss (la lAct lg lGrp : Int) : Int := la * lAct + lg * lGrp

theorem klFreeBits_ge_kappa (kl kappa : Int) : kappa <= klFreeBits kl kappa := by
  unfold klFreeBits
  split
  · exact Int.le_refl kappa
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem klFreeBits_ge_kl (kl kappa : Int) : kl <= klFreeBits kl kappa := by
  unfold klFreeBits
  split
  · next h => exact h
  · exact Int.le_refl kl

theorem klFreeBits_nonneg_of_kappa {kl kappa : Int} (hk : 0 <= kappa) :
    0 <= klFreeBits kl kappa :=
  Int.le_trans hk (klFreeBits_ge_kappa kl kappa)

theorem klFreeBits_floor_active {kl kappa : Int} (h : kl <= kappa) :
    klFreeBits kl kappa = kappa := by
  unfold klFreeBits
  split
  · rfl
  · next hn => exact absurd h hn

theorem klFreeBits_above_floor {kl kappa : Int} (h : kappa <= kl) :
    klFreeBits kl kappa = kl := by
  unfold klFreeBits
  split
  · next h1 => exact Int.le_antisymm h h1
  · rfl

theorem klFreeBits_idem (x : Int) : klFreeBits x x = x :=
  klFreeBits_floor_active (Int.le_refl x)

theorem klFreeBits_zero_floor {kl : Int} (h : 0 <= kl) : klFreeBits kl 0 = kl :=
  klFreeBits_above_floor h

theorem klFreeBits_comm (a b : Int) : klFreeBits a b = klFreeBits b a := by
  unfold klFreeBits
  split
  · next h1 =>
    split
    · next h2 => exact Int.le_antisymm h2 h1
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem klFreeBits_shift (kl kappa c : Int) :
    klFreeBits (kl + c) (kappa + c) = klFreeBits kl kappa + c := by
  unfold klFreeBits
  split
  · next h1 =>
    have h0 := Int.sub_le_sub_right h1 c
    rw [Int.add_sub_cancel, Int.add_sub_cancel] at h0
    split
    · rfl
    · next hn => exact absurd h0 hn
  · next hn1 =>
    split
    · next h0 => exact absurd (Int.add_le_add_right h0 c) hn1
    · rfl

theorem klFreeBits_mono_kl {k1 k2 kappa : Int} (h : k1 <= k2) :
    klFreeBits k1 kappa <= klFreeBits k2 kappa := by
  unfold klFreeBits
  split
  · split
    · exact Int.le_refl kappa
    · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)
  · split
    · next h1 => exact Int.le_trans h h1
    · exact h

theorem klFreeBits_mono_kappa {kl k1 k2 : Int} (h : k1 <= k2) :
    klFreeBits kl k1 <= klFreeBits kl k2 := by
  rw [klFreeBits_comm kl k1, klFreeBits_comm kl k2]
  exact klFreeBits_mono_kl h

theorem compositeLoss_nonneg {la lAct lg lGrp : Int}
    (hla : 0 <= la) (ha : 0 <= lAct) (hlg : 0 <= lg) (hg : 0 <= lGrp) :
    0 <= compositeLoss la lAct lg lGrp :=
  Int.add_nonneg (Int.mul_nonneg hla ha) (Int.mul_nonneg hlg hg)

theorem compositeLoss_ge_action {la lAct lg lGrp : Int} (hlg : 0 <= lg) (hg : 0 <= lGrp) :
    la * lAct <= compositeLoss la lAct lg lGrp :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg hlg hg)

theorem compositeLoss_ge_group {la lAct lg lGrp : Int} (hla : 0 <= la) (ha : 0 <= lAct) :
    lg * lGrp <= compositeLoss la lAct lg lGrp :=
  Int.le_add_of_nonneg_left (Int.mul_nonneg hla ha)

theorem compositeLoss_zero_group (la lAct lg : Int) :
    compositeLoss la lAct lg 0 = la * lAct := by
  unfold compositeLoss
  rw [Int.mul_zero, Int.add_zero]

theorem compositeLoss_mono_act {la a1 a2 lg lGrp : Int} (hla : 0 <= la) (ha : a1 <= a2) :
    compositeLoss la a1 lg lGrp <= compositeLoss la a2 lg lGrp :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left ha hla) (lg * lGrp)

theorem compositeLoss_mono_grp {la lAct lg g1 g2 : Int} (hlg : 0 <= lg) (hg : g1 <= g2) :
    compositeLoss la lAct lg g1 <= compositeLoss la lAct lg g2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hg hlg) (la * lAct)

theorem klFreeBits_sample_floor : klFreeBits 1 4 = 4 := rfl

theorem klFreeBits_sample_above : klFreeBits 7 3 = 7 := rfl

theorem compositeLoss_sample : compositeLoss 2 5 3 4 = 22 := rfl

end WorldModelKlFreebitsHinge
