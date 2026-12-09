-- ScalarizedGamsMcpComplementarity.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10059

namespace ScalarizedGamsMcpComplementarity

def isMcpAt (lo hi x f : Int) : Prop :=
  lo <= x ∧ x <= hi ∧
    (x = lo → 0 <= f) ∧
    (x = hi → f <= 0) ∧
    (lo < x → x < hi → f = 0)

def viHolds (lo hi x f : Int) : Prop :=
  lo <= x ∧ x <= hi ∧ ∀ y : Int, lo <= y → y <= hi → 0 <= (y - x) * f

def isNcp (x f : Int) : Prop := 0 <= x ∧ 0 <= f ∧ x * f = 0

def boxClamp (lo hi a : Int) : Int :=
  if a < lo then lo else if hi < a then hi else a

def gamsRes (lhs rhs : Int) : Int := lhs - rhs

theorem mcp_interior_implies_vi (lo hi x f : Int)
    (hx1 : lo < x) (hx2 : x < hi) (hf : f = 0) :
    viHolds lo hi x f := by
  refine ⟨Int.le_of_lt hx1, Int.le_of_lt hx2, ?_⟩
  intro y _ _
  rw [hf, Int.mul_zero]
  exact Int.le_refl 0

theorem mcp_lower_implies_vi (lo hi f : Int) (hlh : lo <= hi) (hf : 0 <= f) :
    viHolds lo hi lo f := by
  refine ⟨Int.le_refl lo, hlh, ?_⟩
  intro y hy1 _
  exact Int.mul_nonneg (Int.sub_nonneg.mpr hy1) hf

theorem mcp_upper_implies_vi (lo hi f : Int) (hlh : lo <= hi) (hf : f <= 0) :
    viHolds lo hi hi f := by
  refine ⟨hlh, Int.le_refl hi, ?_⟩
  intro y _ hy2
  have h1 : 0 <= hi - y := Int.sub_nonneg.mpr hy2
  have h2 : 0 <= -f := by simpa [Int.zero_sub] using (Int.sub_nonneg.mpr hf)
  have hp : 0 <= (hi - y) * (-f) := Int.mul_nonneg h1 h2
  have heq : (hi - y) * (-f) = (y - hi) * f := by
    rw [Int.mul_neg, Int.sub_mul, Int.sub_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg,
        Int.neg_add, Int.neg_neg, Int.add_comm]
  rwa [heq] at hp

theorem mcp_implies_vi (lo hi x f : Int) (hm : isMcpAt lo hi x f) :
    viHolds lo hi x f := by
  rcases hm with ⟨hxlo, hxhi, h1, h2, h3⟩
  if hlo : x = lo then
    rw [hlo]
    exact mcp_lower_implies_vi lo hi f (hlo ▸ hxhi) (h1 hlo)
  else if hhi : x = hi then
    rw [hhi]
    exact mcp_upper_implies_vi lo hi f (hhi ▸ hxlo) (h2 hhi)
  else
    have hlt1 : lo < x :=
      if hgt : lo < x then hgt else
        absurd (Int.le_antisymm (Int.not_lt.mp hgt) hxlo) hlo
    have hlt2 : x < hi :=
      if hgt : x < hi then hgt else
        absurd (Int.le_antisymm hxhi (Int.not_lt.mp hgt)) hhi
    exact mcp_interior_implies_vi lo hi x f hlt1 hlt2 (h3 hlt1 hlt2)

theorem ncp_product_zero_left (f : Int) (hf : 0 <= f) : isNcp 0 f :=
  ⟨Int.le_refl 0, hf, Int.zero_mul f⟩

theorem ncp_product_zero_right (x : Int) (hx : 0 <= x) : isNcp x 0 :=
  ⟨hx, Int.le_refl 0, Int.mul_zero x⟩

theorem ncp_implies_min_zero (x f : Int) (h : isNcp x f) :
    (if x <= f then x else f) = 0 := by
  rcases h with ⟨hx, hf, hmul⟩
  rcases Int.mul_eq_zero.mp hmul with rfl | rfl
  · split
    · rfl
    · rename_i hn; exact absurd hf hn
  · split
    · rename_i hle; exact Int.le_antisymm hle hx
    · rfl

theorem min_zero_implies_ncp (x f : Int) (h : (if x <= f then x else f) = 0) :
    isNcp x f := by
  split at h
  · rename_i hle
    rw [h] at hle ⊢
    exact ncp_product_zero_left f hle
  · rename_i hnle
    rw [h] at hnle ⊢
    exact ncp_product_zero_right x (Int.le_of_lt (Int.lt_of_not_ge hnle))

theorem fb_sq_identity (x f : Int) :
    (x + f) * (x + f) - (x * x + f * f) = 2 * (x * f) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm f x]
  simp only [Int.sub_eq_add_neg]
  have ha : x * x + x * f + (x * f + f * f) + -(x * x + f * f) =
      (x * x + -(x * x)) + (f * f + -(f * f)) + (x * f + x * f) := by
    rw [Int.neg_add]
    ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]

theorem ncp_satisfies_fb_eq (x f : Int) (h : isNcp x f) :
    (x + f) * (x + f) = x * x + f * f := by
  have hid := fb_sq_identity x f
  rw [h.2.2, Int.mul_zero] at hid
  exact Int.sub_eq_zero.mp hid

theorem fb_eq_implies_product_zero (x f : Int) (heq : (x + f) * (x + f) = x * x + f * f) :
    x * f = 0 := by
  have hid := fb_sq_identity x f
  have hz : (x + f) * (x + f) - (x * x + f * f) = 0 := Int.sub_eq_zero.mpr heq
  rw [hz] at hid
  rcases Int.mul_eq_zero.mp hid.symm with h2 | hxf
  · exact absurd h2 (by decide)
  · exact hxf

theorem boxClamp_id_of_mem (lo hi x : Int) (h1 : lo <= x) (h2 : x <= hi) :
    boxClamp lo hi x = x := by
  dsimp [boxClamp]
  split
  · rename_i hlt; exact absurd hlt (Int.not_lt.mpr h1)
  · split
    · rename_i hgt; exact absurd hgt (Int.not_lt.mpr h2)
    · rfl

theorem boxClamp_lower_bound (lo hi a : Int) (hlh : lo <= hi) :
    lo <= boxClamp lo hi a := by
  dsimp [boxClamp]
  split
  · exact Int.le_refl lo
  · rename_i hnl
    split
    · exact hlh
    · exact Int.not_lt.mp hnl

theorem boxClamp_upper_bound (lo hi a : Int) (hlh : lo <= hi) :
    boxClamp lo hi a <= hi := by
  dsimp [boxClamp]
  split
  · exact hlh
  · split
    · exact Int.le_refl hi
    · rename_i hnh; exact Int.not_lt.mp hnh

theorem boxClamp_at_lower_eq (lo hi : Int) (hlh : lo <= hi) :
    boxClamp lo hi lo = lo := by
  dsimp [boxClamp]
  split
  · rename_i hlt; exact absurd hlt (Int.lt_irrefl lo)
  · split
    · rename_i hgt; exact absurd hgt (Int.not_lt.mpr hlh)
    · rfl

theorem boxClamp_below_returns_lo (lo hi a : Int) (ha : a < lo) :
    boxClamp lo hi a = lo := by
  dsimp [boxClamp]
  split
  · rfl
  · rename_i hna; exact absurd ha hna

theorem boxClamp_above_returns_hi (lo hi a : Int) (hlh : lo <= hi) (ha : hi < a) :
    boxClamp lo hi a = hi := by
  dsimp [boxClamp]
  split
  · rename_i hlt; exact absurd hlt (Int.not_lt.mpr (Int.le_trans hlh (Int.le_of_lt ha)))
  · rfl

theorem gamsRes_zero_iff (lhs rhs : Int) :
    gamsRes lhs rhs = 0 ↔ lhs = rhs :=
  ⟨Int.sub_eq_zero.mp, fun h => Int.sub_eq_zero.mpr h⟩

theorem gamsRes_antisymm (a b : Int) :
    gamsRes a b = -gamsRes b a := by
  dsimp [gamsRes]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem gamsRes_nonneg_iff (lhs rhs : Int) :
    0 <= gamsRes lhs rhs ↔ rhs <= lhs :=
  Int.sub_nonneg

end ScalarizedGamsMcpComplementarity
