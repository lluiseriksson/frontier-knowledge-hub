/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10944
  Meng et al. — JAM Joint-Embedding Action Latent Regularizer & Shape Loss Bounds
  (20 theorems, Init-only).
-/

namespace JamLatentRegBound

def isoReg (mu sig : Int) : Int := mu * mu + (sig - 1) * (sig - 1)

def jamObj (mu sig w lShape : Int) : Int := isoReg mu sig + w * lShape

theorem jm_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem jm_sq_zero_eq {x : Int} (hx : x * x = 0) : x = 0 := by
  match x with
  | Int.ofNat 0 => rfl
  | Int.ofNat (k + 1) =>
    have h0 : Int.ofNat ((k + 1) * (k + 1)) = Int.ofNat 0 := hx
    cases h0
  | Int.negSucc k =>
    have hns : Int.negSucc k * Int.negSucc k = Int.ofNat ((k + 1) * (k + 1)) := rfl
    rw [hns] at hx
    cases hx

theorem isoReg_nonneg (mu sig : Int) : 0 <= isoReg mu sig :=
  Int.add_nonneg (jm_sq_nonneg mu) (jm_sq_nonneg (sig - 1))

theorem isoReg_at_standard : isoReg 0 1 = 0 := by
  unfold isoReg
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem isoReg_even_mu (mu sig : Int) : isoReg (-mu) sig = isoReg mu sig := by
  unfold isoReg
  rw [Int.neg_mul_neg]

theorem isoReg_ge_muSq (mu sig : Int) : mu * mu <= isoReg mu sig := by
  unfold isoReg
  have h := Int.add_le_add_left (jm_sq_nonneg (sig - 1)) (mu * mu)
  rw [Int.add_zero] at h
  exact h

theorem isoReg_ge_sigSq (mu sig : Int) : (sig - 1) * (sig - 1) <= isoReg mu sig := by
  unfold isoReg
  have h := Int.add_le_add_right (jm_sq_nonneg mu) ((sig - 1) * (sig - 1))
  rw [Int.zero_add] at h
  exact h

theorem isoReg_zero_iff (mu sig : Int) : isoReg mu sig = 0 <-> (mu = 0 /\ sig = 1) := by
  apply Iff.intro
  · intro hz
    have h1 := isoReg_ge_muSq mu sig
    have h2 := isoReg_ge_sigSq mu sig
    rw [hz] at h1 h2
    have hm : mu = 0 := jm_sq_zero_eq (Int.le_antisymm h1 (jm_sq_nonneg mu))
    have hs : sig - 1 = 0 := jm_sq_zero_eq (Int.le_antisymm h2 (jm_sq_nonneg (sig - 1)))
    exact And.intro hm (Int.eq_of_sub_eq_zero hs)
  · intro h
    rw [h.1, h.2]
    exact isoReg_at_standard

theorem isoReg_sig_expand (mu sig : Int) :
    isoReg mu sig = mu * mu + sig * sig + 1 - 2 * sig := by
  unfold isoReg
  have hs : (sig - 1) * (sig - 1) = (sig * sig + 1) - 2 * sig := by
    rw [Int.sub_mul sig 1 (sig - 1), Int.mul_sub sig sig 1, Int.mul_sub 1 sig 1]
    rw [Int.mul_one sig, Int.one_mul sig, Int.mul_one 1]
    rw [@Int.sub_eq_add_neg (sig * sig) sig, @Int.sub_eq_add_neg sig 1]
    rw [@Int.sub_eq_add_neg (sig * sig + -sig) (sig + -1), @Int.neg_add sig (-1), Int.neg_neg]
    rw [Int.add_assoc (sig * sig) (-sig) (-sig + 1), <- Int.add_assoc (-sig) (-sig) 1]
    rw [Int.add_comm (-sig + -sig) 1, <- Int.add_assoc (sig * sig) 1 (-sig + -sig)]
    rw [<- @Int.neg_add sig sig, <- Int.two_mul sig, <- @Int.sub_eq_add_neg (sig * sig + 1) (2 * sig)]
  rw [hs, @Int.sub_eq_add_neg (sig * sig + 1) (2 * sig)]
  rw [<- Int.add_assoc (mu * mu) (sig * sig + 1) (-(2 * sig))]
  rw [<- Int.add_assoc (mu * mu) (sig * sig) 1]
  rw [<- @Int.sub_eq_add_neg (mu * mu + sig * sig + 1) (2 * sig)]

theorem isoReg_sig_symm (mu d : Int) : isoReg mu (1 - d) = isoReg mu (1 + d) := by
  unfold isoReg
  have h1 : (1 - d) - 1 = -d := by
    rw [@Int.sub_eq_add_neg (1 - d) 1, @Int.sub_eq_add_neg 1 d, Int.add_comm 1 (-d)]
    rw [Int.add_assoc (-d) 1 (-1), Int.add_right_neg, Int.add_zero]
  have h2 : (1 + d) - 1 = d := by
    rw [Int.add_comm 1 d, Int.add_sub_cancel]
  rw [h1, h2, Int.neg_mul_neg]

theorem jamObj_nonneg {mu sig w lShape : Int} (hw : 0 <= w) (hl : 0 <= lShape) :
    0 <= jamObj mu sig w lShape :=
  Int.add_nonneg (isoReg_nonneg mu sig) (Int.mul_nonneg hw hl)

theorem jamObj_ge_iso {mu sig w lShape : Int} (hw : 0 <= w) (hl : 0 <= lShape) :
    isoReg mu sig <= jamObj mu sig w lShape := by
  unfold jamObj
  have h := Int.add_le_add_left (Int.mul_nonneg hw hl) (isoReg mu sig)
  rw [Int.add_zero] at h
  exact h

theorem jamObj_ge_shape (mu sig w lShape : Int) :
    w * lShape <= jamObj mu sig w lShape := by
  unfold jamObj
  have h := Int.add_le_add_right (isoReg_nonneg mu sig) (w * lShape)
  rw [Int.zero_add] at h
  exact h

theorem jamObj_zero_shape (mu sig w : Int) : jamObj mu sig w 0 = isoReg mu sig := by
  unfold jamObj
  rw [Int.mul_zero, Int.add_zero]

theorem jamObj_zero_weight (mu sig lShape : Int) : jamObj mu sig 0 lShape = isoReg mu sig := by
  unfold jamObj
  rw [Int.zero_mul, Int.add_zero]

theorem jamObj_standard_prior (w lShape : Int) : jamObj 0 1 w lShape = w * lShape := by
  unfold jamObj
  rw [isoReg_at_standard, Int.zero_add]

theorem jamObj_mono_shape {mu sig w s1 s2 : Int} (hw : 0 <= w) (hs : s1 <= s2) :
    jamObj mu sig w s1 <= jamObj mu sig w s2 := by
  unfold jamObj
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hs hw) (isoReg mu sig)

theorem jamObj_mono_weight {mu sig w1 w2 lShape : Int} (hl : 0 <= lShape) (hw : w1 <= w2) :
    jamObj mu sig w1 lShape <= jamObj mu sig w2 lShape := by
  unfold jamObj
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hw hl) (isoReg mu sig)

theorem isoReg_pos_mu {mu sig : Int} (hm : 0 < mu) : 0 < isoReg mu sig :=
  Int.lt_of_lt_of_le (Int.mul_pos hm hm) (isoReg_ge_muSq mu sig)

theorem isoReg_zero_sig (mu : Int) : isoReg mu 0 = mu * mu + 1 := by
  unfold isoReg
  rfl

end JamLatentRegBound
