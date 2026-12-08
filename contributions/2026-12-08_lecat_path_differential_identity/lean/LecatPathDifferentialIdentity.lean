/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11457
  Uppuluri et al. — LECAT Training Path Differential & Latent Update
  (20 theorems, Init-only).
-/

namespace LecatPathDifferentialIdentity

def blendY (u c lam : Int) : Int := u + lam * (c - u)

def pathTan (u c lam du dc dlam : Int) : Int :=
  du + lam * (dc - du) + (c - u) * dlam

def latentUpd (h alph g dh : Int) : Int := h + alph * g * dh

def modFeat (q gam bet : Int) : Int := q * (1 + gam) + bet

theorem blendY_at_zero (u c : Int) : blendY u c 0 = u := by
  unfold blendY
  rw [Int.zero_mul, Int.add_zero]

theorem blendY_at_one (u c : Int) : blendY u c 1 = c := by
  unfold blendY
  rw [Int.one_mul, Int.add_comm u (c - u), Int.sub_add_cancel]

theorem blendY_const (x lam : Int) : blendY x x lam = x := by
  unfold blendY
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem blendY_lower {u c lam : Int} (h0 : 0 <= lam) (huc : u <= c) :
    u <= blendY u c lam := by
  unfold blendY
  have ha := Int.add_le_add_left (Int.mul_nonneg h0 (Int.sub_nonneg_of_le huc)) u
  rw [Int.add_zero] at ha
  exact ha

theorem blendY_upper {u c lam : Int} (h1 : lam <= 1) (huc : u <= c) :
    blendY u c lam <= c := by
  unfold blendY
  have hle : lam * (c - u) <= 1 * (c - u) :=
    Int.mul_le_mul_of_nonneg_right h1 (Int.sub_nonneg_of_le huc)
  rw [Int.one_mul] at hle
  have ha := Int.add_le_add_left hle u
  rw [Int.add_comm u (c - u), Int.sub_add_cancel] at ha
  exact ha

theorem blendY_mono_lam {u c l1 l2 : Int} (hl : l1 <= l2) (huc : u <= c) :
    blendY u c l1 <= blendY u c l2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hl (Int.sub_nonneg_of_le huc)) u

theorem blendY_finite_diff (u c lam du dc dlam : Int) :
    blendY (u + du) (c + dc) (lam + dlam) - blendY u c lam
      = pathTan u c lam du dc dlam + dlam * (dc - du) := by
  unfold blendY pathTan
  have hdiff : (c + dc) - (u + du) = (c - u) + (dc - du) := by
    rw [@Int.sub_eq_add_neg (c + dc) (u + du), @Int.neg_add u du]
    rw [Int.add_assoc c dc (-u + -du), Int.add_comm dc (-u + -du)]
    rw [Int.add_assoc (-u) (-du) dc, Int.add_comm (-du) dc, <- Int.add_assoc c (-u) (dc + -du)]
    rw [<- @Int.sub_eq_add_neg c u, <- @Int.sub_eq_add_neg dc du]
  rw [hdiff, Int.add_mul lam dlam ((c - u) + (dc - du))]
  rw [@Int.mul_add lam (c - u) (dc - du), @Int.mul_add dlam (c - u) (dc - du)]
  rw [Int.add_assoc (lam * (c - u)) (lam * (dc - du)) (dlam * (c - u) + dlam * (dc - du))]
  rw [Int.add_assoc u du (lam * (c - u) + (lam * (dc - du) + (dlam * (c - u) + dlam * (dc - du))))]
  rw [Int.add_comm du (lam * (c - u) + (lam * (dc - du) + (dlam * (c - u) + dlam * (dc - du))))]
  rw [Int.add_assoc (lam * (c - u)) (lam * (dc - du) + (dlam * (c - u) + dlam * (dc - du))) du]
  rw [<- Int.add_assoc u (lam * (c - u)) ((lam * (dc - du) + (dlam * (c - u) + dlam * (dc - du))) + du)]
  rw [Int.add_comm (u + lam * (c - u)) _]
  rw [Int.add_sub_cancel]
  rw [Int.add_comm (lam * (dc - du) + (dlam * (c - u) + dlam * (dc - du))) du]
  rw [<- Int.add_assoc du (lam * (dc - du)) (dlam * (c - u) + dlam * (dc - du))]
  rw [<- Int.add_assoc (du + lam * (dc - du)) (dlam * (c - u)) (dlam * (dc - du))]
  rw [Int.mul_comm dlam (c - u)]

theorem blendY_exact_tan_at_zero_dlam (u c lam du dc : Int) :
    blendY (u + du) (c + dc) lam - blendY u c lam = pathTan u c lam du dc 0 := by
  have h := blendY_finite_diff u c lam du dc 0
  rw [Int.add_zero, Int.zero_mul, Int.add_zero] at h
  exact h

theorem pathTan_zero_steps (u c lam : Int) : pathTan u c lam 0 0 0 = 0 := by
  unfold pathTan
  rw [Int.sub_self, Int.mul_zero, Int.add_zero, Int.mul_zero, Int.add_zero]

theorem pathTan_at_zero_lam (u c du dc dlam : Int) :
    pathTan u c 0 du dc dlam = du + (c - u) * dlam := by
  unfold pathTan
  rw [Int.zero_mul, Int.add_zero]

theorem latentUpd_zero_step (h alph g : Int) : latentUpd h alph g 0 = h := by
  unfold latentUpd
  rw [Int.mul_zero, Int.add_zero]

theorem latentUpd_zero_gate (h alph dh : Int) : latentUpd h alph 0 dh = h := by
  unfold latentUpd
  rw [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem latentUpd_nonneg {h alph g dh : Int}
    (hh : 0 <= h) (ha : 0 <= alph) (hg : 0 <= g) (hd : 0 <= dh) :
    0 <= latentUpd h alph g dh :=
  Int.add_nonneg hh (Int.mul_nonneg (Int.mul_nonneg ha hg) hd)

theorem latentUpd_mono_dh {h alph g d1 d2 : Int} (ha : 0 <= alph) (hg : 0 <= g) (hd : d1 <= d2) :
    latentUpd h alph g d1 <= latentUpd h alph g d2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hd (Int.mul_nonneg ha hg)) h

theorem modFeat_identity (q : Int) : modFeat q 0 0 = q := by
  unfold modFeat
  rw [Int.add_zero 1, Int.mul_one, Int.add_zero]

theorem modFeat_mono_q {q1 q2 gam bet : Int} (hg : -1 <= gam) (hq : q1 <= q2) :
    modFeat q1 gam bet <= modFeat q2 gam bet := by
  have h1g : 0 <= 1 + gam := by
    have ha := Int.add_le_add_left hg 1
    rw [Int.add_right_neg] at ha
    exact ha
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hq h1g) bet

theorem modFeat_mono_bet {q gam b1 b2 : Int} (hb : b1 <= b2) :
    modFeat q gam b1 <= modFeat q gam b2 :=
  Int.add_le_add_left hb _

theorem blendY_sample0 : blendY 2 8 0 = 2 := rfl

theorem blendY_sample1 : blendY 2 8 1 = 8 := rfl

theorem latentUpd_sample : latentUpd 10 2 1 3 = 16 := rfl

end LecatPathDifferentialIdentity
