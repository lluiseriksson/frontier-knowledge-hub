/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11597
  Holst et al. — The disruption index measures reference counts, not breakthroughs
  (20 theorems, Init-only).
-/

namespace DisruptionIndexReferenceBounds

def cdNum (nf nb : Int) : Int := nf - nb

def cdDen (nf nb nr : Int) : Int := nf + nb + nr

def nrNorm (nr refs : Nat) : Nat := nr - refs

theorem cdNum_le_den {nf nb nr : Int} (hnb : 0 <= nb) (hnr : 0 <= nr) :
    cdNum nf nb <= cdDen nf nb nr := by
  unfold cdNum cdDen
  have h1 : nf - nb <= nf := by
    rw [@Int.sub_eq_add_neg nf nb]
    have hneg : -nb <= 0 := Int.neg_nonpos_of_nonneg hnb
    have h := Int.add_le_add_left hneg nf
    rw [Int.add_zero] at h
    exact h
  have h2 : nf <= nf + (nb + nr) := by
    have hsum : 0 <= nb + nr := Int.add_nonneg hnb hnr
    have h := Int.add_le_add_left hsum nf
    rw [Int.add_zero] at h
    exact h
  rw [Int.add_assoc]
  exact Int.le_trans h1 h2

theorem neg_den_le_cdNum {nf nb nr : Int} (hnf : 0 <= nf) (hnr : 0 <= nr) :
    -(cdDen nf nb nr) <= cdNum nf nb := by
  unfold cdNum cdDen
  have hnb : -nb <= nf - nb := by
    rw [@Int.sub_eq_add_neg nf nb]
    have h := Int.add_le_add_right hnf (-nb)
    rw [Int.zero_add] at h
    exact h
  have hlow : -(nf + nb + nr) <= -nb := by
    have h1 : nb <= nf + nb := by
      have h := Int.add_le_add_right hnf nb
      rw [Int.zero_add] at h
      exact h
    have h2 : nf + nb <= nf + nb + nr := by
      have h := Int.add_le_add_left hnr (nf + nb)
      rw [Int.add_zero] at h
      exact h
    exact Int.neg_le_neg (Int.le_trans h1 h2)
  exact Int.le_trans hlow hnb

theorem cdDen_nonneg {nf nb nr : Int} (hnf : 0 <= nf) (hnb : 0 <= nb) (hnr : 0 <= nr) :
    0 <= cdDen nf nb nr :=
  Int.add_nonneg (Int.add_nonneg hnf hnb) hnr

theorem cdDen_pos_of_nr {nf nb nr : Int} (hnf : 0 <= nf) (hnb : 0 <= nb) (hnr : 0 < nr) :
    0 < cdDen nf nb nr := by
  unfold cdDen
  have hfb : 0 <= nf + nb := Int.add_nonneg hnf hnb
  have h := Int.add_lt_add_left hnr (nf + nb)
  rw [Int.add_zero] at h
  exact Int.lt_of_le_of_lt hfb h

theorem cdNum_antisymm (nf nb : Int) : cdNum nf nb = -(cdNum nb nf) := by
  unfold cdNum
  exact (Int.neg_sub nb nf).symm

theorem cdNum_balanced (n : Int) : cdNum n n = 0 := Int.sub_self n

theorem cdNum_pure_consol (nb : Int) : cdNum 0 nb = -nb := Int.zero_sub nb

theorem cdNum_pure_disrupt (nf : Int) : cdNum nf 0 = nf := Int.sub_zero nf

theorem cdDen_mono_nr {nf nb n1 n2 : Int} (h : n1 <= n2) :
    cdDen nf nb n1 <= cdDen nf nb n2 :=
  Int.add_le_add_left h (nf + nb)

theorem cdDen_ge_nr {nf nb nr : Int} (hnf : 0 <= nf) (hnb : 0 <= nb) :
    nr <= cdDen nf nb nr := by
  unfold cdDen
  have h := Int.add_le_add_right (Int.add_nonneg hnf hnb) nr
  rw [Int.zero_add] at h
  exact h

theorem nrNorm_le_nr (nr refs : Nat) : nrNorm nr refs <= nr :=
  Nat.sub_le nr refs

theorem nrNorm_zero_when_le {nr refs : Nat} (h : nr <= refs) : nrNorm nr refs = 0 :=
  Nat.sub_eq_zero_of_le h

theorem nrNorm_zero_refs (nr : Nat) : nrNorm nr 0 = nr :=
  Nat.sub_zero nr

theorem nrNorm_mono {n1 n2 refs : Nat} (h : n1 <= n2) :
    nrNorm n1 refs <= nrNorm n2 refs :=
  Nat.sub_le_sub_right h refs

theorem nrNorm_anti_refs {nr r1 r2 : Nat} (h : r1 <= r2) :
    nrNorm nr r2 <= nrNorm nr r1 :=
  Nat.sub_le_sub_left h nr

theorem cd_bounds_zero_diff (nr : Int) (hnr : 0 <= nr) :
    cdNum 5 5 <= cdDen 5 5 nr :=
  cdNum_le_den (by decide) hnr

theorem mcd_num_factor_nonneg {nf nb : Int} (hnf : 0 <= nf) (hnb : 0 <= nb) :
    0 <= nf + nb :=
  Int.add_nonneg hnf hnb

theorem cdNum_sample_pos : cdNum 12 4 = 8 := rfl

theorem cdDen_sample : cdDen 12 4 20 = 36 := rfl

theorem nrNorm_sample : nrNorm 20 3 = 17 := rfl

end DisruptionIndexReferenceBounds
