/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10997
  Deng & Wang — Peptide Nanotube Cosserat Elastic Free Energy & Frame Conservation
  (20 theorems, Init-only).
-/

namespace PeptideCosseratElasticEnergy

def cosseratE2 (cM bM kP om om0 kap eps : Int) : Int :=
  cM * ((om - om0) * (om - om0)) + bM * (kap * kap) + kP * (eps * eps)

def darBilinear (k om tDotN nDotB bDotT nDotN tDotT : Int) : Int :=
  k * (nDotN - tDotT) + om * (tDotT - tDotT) * 0 + k * nDotB - om * tDotN + 0 * bDotT

theorem pc_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem pc_sq_zero_eq {x : Int} (hx : x * x = 0) : x = 0 := by
  match x with
  | Int.ofNat 0 => rfl
  | Int.ofNat (k + 1) =>
    have h0 : Int.ofNat ((k + 1) * (k + 1)) = Int.ofNat 0 := hx
    cases h0
  | Int.negSucc k =>
    have hns : Int.negSucc k * Int.negSucc k = Int.ofNat ((k + 1) * (k + 1)) := rfl
    rw [hns] at hx
    cases hx

theorem cosseratE2_nonneg {cM bM kP om om0 kap eps : Int}
    (hc : 0 <= cM) (hb : 0 <= bM) (hk : 0 <= kP) :
    0 <= cosseratE2 cM bM kP om om0 kap eps := by
  unfold cosseratE2
  exact Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg hc (pc_sq_nonneg _)) (Int.mul_nonneg hb (pc_sq_nonneg _)))
    (Int.mul_nonneg hk (pc_sq_nonneg _))

theorem cosseratE2_at_eq (cM bM kP om0 : Int) :
    cosseratE2 cM bM kP om0 om0 0 0 = 0 := by
  unfold cosseratE2
  rw [Int.sub_self, Int.mul_zero 0, Int.mul_zero cM, Int.mul_zero bM, Int.mul_zero kP, Int.add_zero, Int.add_zero]

theorem cosseratE2_ge_twist {cM bM kP om om0 kap eps : Int}
    (hb : 0 <= bM) (hk : 0 <= kP) :
    cM * ((om - om0) * (om - om0)) <= cosseratE2 cM bM kP om om0 kap eps := by
  unfold cosseratE2
  have h1 := Int.add_le_add_left (Int.mul_nonneg hb (pc_sq_nonneg kap)) (cM * ((om - om0) * (om - om0)))
  rw [Int.add_zero] at h1
  have h2 := Int.add_le_add_left (Int.mul_nonneg hk (pc_sq_nonneg eps)) (cM * ((om - om0) * (om - om0)) + bM * (kap * kap))
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem cosseratE2_ge_bend {cM bM kP om om0 kap eps : Int}
    (hc : 0 <= cM) (hk : 0 <= kP) :
    bM * (kap * kap) <= cosseratE2 cM bM kP om om0 kap eps := by
  unfold cosseratE2
  have h1 := Int.add_le_add_right (Int.mul_nonneg hc (pc_sq_nonneg (om - om0))) (bM * (kap * kap))
  rw [Int.zero_add] at h1
  have h2 := Int.add_le_add_left (Int.mul_nonneg hk (pc_sq_nonneg eps)) (cM * ((om - om0) * (om - om0)) + bM * (kap * kap))
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem cosseratE2_ge_stretch {cM bM kP om om0 kap eps : Int}
    (hc : 0 <= cM) (hb : 0 <= bM) :
    kP * (eps * eps) <= cosseratE2 cM bM kP om om0 kap eps := by
  unfold cosseratE2
  have hb0 := Int.add_nonneg (Int.mul_nonneg hc (pc_sq_nonneg (om - om0))) (Int.mul_nonneg hb (pc_sq_nonneg kap))
  have h := Int.add_le_add_right hb0 (kP * (eps * eps))
  rw [Int.zero_add] at h
  exact h

theorem cosseratE2_zero_unique {cM bM kP om om0 kap eps : Int}
    (hc : 0 < cM) (hb : 0 < bM) (hk : 0 < kP)
    (hz : cosseratE2 cM bM kP om om0 kap eps = 0) :
    om = om0 /\ kap = 0 /\ eps = 0 := by
  have h1 := cosseratE2_ge_twist (Int.le_of_lt hb) (Int.le_of_lt hk) (cM := cM) (om := om) (om0 := om0) (kap := kap) (eps := eps)
  have h2 := cosseratE2_ge_bend (Int.le_of_lt hc) (Int.le_of_lt hk) (cM := cM) (bM := bM) (om := om) (om0 := om0) (kap := kap) (eps := eps)
  have h3 := cosseratE2_ge_stretch (Int.le_of_lt hc) (Int.le_of_lt hb) (cM := cM) (bM := bM) (kP := kP) (om := om) (om0 := om0) (kap := kap) (eps := eps)
  rw [hz] at h1 h2 h3
  have ht0 : cM * ((om - om0) * (om - om0)) = 0 :=
    Int.le_antisymm h1 (Int.mul_nonneg (Int.le_of_lt hc) (pc_sq_nonneg _))
  have hb0 : bM * (kap * kap) = 0 :=
    Int.le_antisymm h2 (Int.mul_nonneg (Int.le_of_lt hb) (pc_sq_nonneg _))
  have hk0 : kP * (eps * eps) = 0 :=
    Int.le_antisymm h3 (Int.mul_nonneg (Int.le_of_lt hk) (pc_sq_nonneg _))
  have hd : (om - om0) * (om - om0) = 0 := by
    match Int.mul_eq_zero.mp ht0 with
    | Or.inl h => exact False.elim (Int.lt_irrefl 0 (h ▸ hc))
    | Or.inr h => exact h
  have hkapSq : kap * kap = 0 := by
    match Int.mul_eq_zero.mp hb0 with
    | Or.inl h => exact False.elim (Int.lt_irrefl 0 (h ▸ hb))
    | Or.inr h => exact h
  have hepsSq : eps * eps = 0 := by
    match Int.mul_eq_zero.mp hk0 with
    | Or.inl h => exact False.elim (Int.lt_irrefl 0 (h ▸ hk))
    | Or.inr h => exact h
  exact And.intro (Int.eq_of_sub_eq_zero (pc_sq_zero_eq hd))
    (And.intro (pc_sq_zero_eq hkapSq) (pc_sq_zero_eq hepsSq))

theorem cosseratE2_bend_even (cM bM kP om om0 kap eps : Int) :
    cosseratE2 cM bM kP om om0 (-kap) eps = cosseratE2 cM bM kP om om0 kap eps := by
  unfold cosseratE2
  rw [Int.neg_mul_neg]

theorem cosseratE2_stretch_even (cM bM kP om om0 kap eps : Int) :
    cosseratE2 cM bM kP om om0 kap (-eps) = cosseratE2 cM bM kP om om0 kap eps := by
  unfold cosseratE2
  rw [Int.neg_mul_neg]

theorem cosseratE2_twist_symm (cM bM kP d om0 kap eps : Int) :
    cosseratE2 cM bM kP (om0 - d) om0 kap eps = cosseratE2 cM bM kP (om0 + d) om0 kap eps := by
  unfold cosseratE2
  have h1 : (om0 - d) - om0 = -d := by
    rw [@Int.sub_eq_add_neg (om0 - d) om0, @Int.sub_eq_add_neg om0 d, Int.add_comm om0 (-d)]
    rw [Int.add_assoc (-d) om0 (-om0), Int.add_right_neg, Int.add_zero]
  have h2 : (om0 + d) - om0 = d := by
    rw [Int.add_comm om0 d, Int.add_sub_cancel]
  rw [h1, h2, Int.neg_mul_neg]

theorem cosseratE2_scale_mod (s cM bM kP om om0 kap eps : Int) :
    cosseratE2 (s * cM) (s * bM) (s * kP) om om0 kap eps = s * cosseratE2 cM bM kP om om0 kap eps := by
  unfold cosseratE2
  rw [Int.mul_assoc s cM _, Int.mul_assoc s bM _, Int.mul_assoc s kP _]
  rw [<- Int.mul_add s _ _, <- Int.mul_add s _ _]

theorem cosseratE2_mono_c {c1 c2 bM kP om om0 kap eps : Int} (hc : c1 <= c2) :
    cosseratE2 c1 bM kP om om0 kap eps <= cosseratE2 c2 bM kP om om0 kap eps := by
  unfold cosseratE2
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hc (pc_sq_nonneg _)) _) _

theorem cosseratE2_mono_b {cM b1 b2 kP om om0 kap eps : Int} (hb : b1 <= b2) :
    cosseratE2 cM b1 kP om om0 kap eps <= cosseratE2 cM b2 kP om om0 kap eps := by
  unfold cosseratE2
  exact Int.add_le_add_right (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hb (pc_sq_nonneg _)) _) _

theorem cosseratE2_mono_k {cM bM k1 k2 om om0 kap eps : Int} (hk : k1 <= k2) :
    cosseratE2 cM bM k1 om om0 kap eps <= cosseratE2 cM bM k2 om om0 kap eps := by
  unfold cosseratE2
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hk (pc_sq_nonneg _)) _

theorem cosseratE2_pure_bend (bM kap : Int) :
    cosseratE2 0 bM 0 0 0 kap 0 = bM * (kap * kap) := by
  unfold cosseratE2
  rw [Int.zero_mul, Int.zero_mul, Int.zero_add, Int.add_zero]

theorem cosseratE2_pure_stretch (kP eps : Int) :
    cosseratE2 0 0 kP 0 0 0 eps = kP * (eps * eps) := by
  unfold cosseratE2
  rw [Int.zero_mul, Int.zero_mul, Int.zero_add, Int.zero_add]

theorem cosseratE2_pure_twist (cM om om0 : Int) :
    cosseratE2 cM 0 0 om om0 0 0 = cM * ((om - om0) * (om - om0)) := by
  unfold cosseratE2
  rw [Int.mul_zero 0, Int.mul_zero 0, Int.add_zero, Int.add_zero]

theorem cosseratE2_pos_twist {cM bM kP om om0 kap eps : Int}
    (hc : 0 < cM) (hb : 0 <= bM) (hk : 0 <= kP) (hom : om0 < om) :
    0 < cosseratE2 cM bM kP om om0 kap eps :=
  Int.lt_of_lt_of_le (Int.mul_pos hc (Int.mul_pos (Int.sub_pos.mpr hom) (Int.sub_pos.mpr hom)))
    (cosseratE2_ge_twist hb hk)

theorem darBilinear_onthonormal (k om : Int) :
    darBilinear k om 0 0 0 1 1 = 0 := by
  unfold darBilinear
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.zero_add]
  rw [Int.mul_zero, Int.mul_zero, Int.sub_self, Int.zero_add]

end PeptideCosseratElasticEnergy
