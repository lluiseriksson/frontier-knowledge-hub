/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11620
  Satyam Rai — What Learned KV-Cache Compensation Actually Repairs
  (20 theorems, Init-only).
-/

namespace KvCacheConvexPartitionAbsorption

def attnMixNum (zx ze ox oe : Int) : Int := zx * ox + ze * oe

def attnPartDen (zx ze : Int) : Int := zx + ze

def absorbNum (lam ox oe lhat : Int) : Int :=
  (1 - lhat) * oe + (lam - lhat) * (ox - oe)

theorem attnPartDen_comm (zx ze : Int) : attnPartDen zx ze = attnPartDen ze zx :=
  Int.add_comm zx ze

theorem attnPartDen_nonneg {zx ze : Int} (hx : 0 <= zx) (he : 0 <= ze) :
    0 <= attnPartDen zx ze :=
  Int.add_nonneg hx he

theorem attnPartDen_ge_zx {zx ze : Int} (he : 0 <= ze) :
    zx <= attnPartDen zx ze := by
  unfold attnPartDen
  have h := Int.add_le_add_left he zx
  rw [Int.add_zero] at h
  exact h

theorem attnPartDen_ge_ze {zx ze : Int} (hx : 0 <= zx) :
    ze <= attnPartDen zx ze := by
  unfold attnPartDen
  have h := Int.add_le_add_right hx ze
  rw [Int.zero_add] at h
  exact h

theorem attnMixNum_diag (zx ze v : Int) :
    attnMixNum zx ze v v = attnPartDen zx ze * v := by
  unfold attnMixNum attnPartDen
  exact (Int.add_mul zx ze v).symm

theorem attnMixNum_zero_evicted (zx ox oe : Int) :
    attnMixNum zx 0 ox oe = zx * ox := by
  unfold attnMixNum
  rw [Int.zero_mul, Int.add_zero]

theorem attnMixNum_zero_kept (ze ox oe : Int) :
    attnMixNum 0 ze ox oe = ze * oe := by
  unfold attnMixNum
  rw [Int.zero_mul, Int.zero_add]

theorem attnMixNum_swap (zx ze ox oe : Int) :
    attnMixNum zx ze ox oe = attnMixNum ze zx oe ox := by
  unfold attnMixNum
  exact Int.add_comm (zx * ox) (ze * oe)

theorem attnMixNum_mono_ox {zx ze x1 x2 oe : Int} (hx : 0 <= zx) (h : x1 <= x2) :
    attnMixNum zx ze x1 oe <= attnMixNum zx ze x2 oe := by
  unfold attnMixNum
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h hx) (ze * oe)

theorem attnMixNum_mono_oe {zx ze ox e1 e2 : Int} (he : 0 <= ze) (h : e1 <= e2) :
    attnMixNum zx ze ox e1 <= attnMixNum zx ze ox e2 := by
  unfold attnMixNum
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h he) (zx * ox)

theorem attnMixNum_lower_bound {zx ze ox oe m : Int}
    (hx : 0 <= zx) (he : 0 <= ze) (h1 : m <= ox) (h2 : m <= oe) :
    attnPartDen zx ze * m <= attnMixNum zx ze ox oe := by
  rw [<- attnMixNum_diag zx ze m]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hx) (Int.mul_le_mul_of_nonneg_left h2 he)

theorem attnMixNum_upper_bound {zx ze ox oe u : Int}
    (hx : 0 <= zx) (he : 0 <= ze) (h1 : ox <= u) (h2 : oe <= u) :
    attnMixNum zx ze ox oe <= attnPartDen zx ze * u := by
  rw [<- attnMixNum_diag zx ze u]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hx) (Int.mul_le_mul_of_nonneg_left h2 he)

theorem absorbNum_when_exact (lam ox oe : Int) :
    absorbNum lam ox oe lam = (1 - lam) * oe := by
  unfold absorbNum
  rw [Int.sub_self lam, Int.zero_mul, Int.add_zero]

theorem absorbNum_when_zero_lhat (lam ox oe : Int) :
    absorbNum lam ox oe 0 = oe + lam * (ox - oe) := by
  unfold absorbNum
  rw [Int.sub_zero, Int.one_mul, Int.sub_zero]

theorem absorbNum_diag_vals (lam v lhat : Int) :
    absorbNum lam v v lhat = (1 - lhat) * v := by
  unfold absorbNum
  rw [Int.sub_self v, Int.mul_zero, Int.add_zero]

theorem absorbNum_full_lhat (lam ox oe : Int) :
    absorbNum lam ox oe 1 = (lam - 1) * (ox - oe) := by
  unfold absorbNum
  rw [Int.sub_self 1, Int.zero_mul, Int.zero_add]

theorem absorbNum_exact_repair_identity (lam ox oe lhat : Int) :
    lhat * ox + absorbNum lam ox oe lhat = lam * ox + (1 - lam) * oe := by
  unfold absorbNum
  rw [@Int.sub_eq_add_neg 1 lhat, Int.add_mul 1 (-lhat) oe, Int.one_mul, Int.neg_mul]
  rw [Int.sub_mul lam lhat (ox - oe), Int.mul_sub lam ox oe, Int.mul_sub lhat ox oe]
  rw [@Int.sub_eq_add_neg 1 lam]
  have hid1 : -(lhat * oe) + ((lam * ox - lam * oe) - (lhat * ox - lhat * oe))
      = -(lhat * ox) + (lam * ox - lam * oe) := by
    rw [@Int.sub_eq_add_neg (lam * ox - lam * oe) (lhat * ox - lhat * oe)]
    rw [@Int.sub_eq_add_neg (lhat * ox) (lhat * oe), @Int.neg_add (lhat * ox) (-(lhat * oe)), Int.neg_neg]
    rw [Int.add_comm (-(lhat * ox)) (lhat * oe)]
    rw [Int.add_comm (lam * ox - lam * oe) (lhat * oe + -(lhat * ox))]
    rw [<- Int.add_assoc (-(lhat * oe)) (lhat * oe + -(lhat * ox)) (lam * ox - lam * oe)]
    rw [<- Int.add_assoc (-(lhat * oe)) (lhat * oe) (-(lhat * ox)), Int.add_left_neg, Int.zero_add]
  rw [Int.add_assoc oe (-(lhat * oe)) _, hid1]
  rw [<- Int.add_assoc (lhat * ox) oe _, Int.add_comm (lhat * ox) oe]
  rw [Int.add_assoc oe (lhat * ox) (-(lhat * ox) + (lam * ox - lam * oe))]
  rw [<- Int.add_assoc (lhat * ox) (-(lhat * ox)) (lam * ox - lam * oe), Int.add_right_neg, Int.zero_add]
  -- Now oe + (lam * ox - lam * oe) = lam * ox + (1 + -lam) * oe
  rw [Int.add_mul 1 (-lam) oe, Int.one_mul, Int.neg_mul]
  rw [@Int.sub_eq_add_neg (lam * ox) (lam * oe), Int.add_comm oe (lam * ox + -(lam * oe))]
  rw [Int.add_assoc (lam * ox) (-(lam * oe)) oe, Int.add_comm (-(lam * oe)) oe]

theorem attnPartDen_sample : attnPartDen 3 5 = 8 := rfl

theorem attnMixNum_sample : attnMixNum 3 1 4 8 = 20 := rfl

theorem absorbNum_sample : absorbNum 3 5 1 1 = 8 := rfl

end KvCacheConvexPartitionAbsorption
