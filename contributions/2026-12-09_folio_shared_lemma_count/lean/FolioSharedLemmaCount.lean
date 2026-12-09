/-
  arXiv:2612.10848 — Folio Shared-Lemma Verifier Call Bounds & Audit Retraction Margins
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace FolioSharedLemmaCount

def lemmaCalls (distinctPairs : Int) : Int := distinctPairs

def reverifyCalls (branches distinctPairs : Int) : Int := branches * distinctPairs

def callSavings (branches distinctPairs : Int) : Int := branches * distinctPairs - distinctPairs

def auditGap (budget stepsUsed : Int) : Int := budget - stepsUsed

theorem lemmaCalls_def (k : Int) : lemmaCalls k = k := rfl

theorem lemmaCalls_mono {k1 k2 : Int} (h : k1 <= k2) : lemmaCalls k1 <= lemmaCalls k2 := h

theorem lemmaCalls_nonneg {k : Int} (h : 0 <= k) : 0 <= lemmaCalls k := h

theorem reverifyCalls_nonneg {b k : Int} (hb : 0 <= b) (hk : 0 <= k) : 0 <= reverifyCalls b k :=
  Int.mul_nonneg hb hk

theorem reverifyCalls_zero_branches (k : Int) : reverifyCalls 0 k = 0 := Int.zero_mul k

theorem reverifyCalls_zero_pairs (b : Int) : reverifyCalls b 0 = 0 := Int.mul_zero b

theorem reverifyCalls_single_branch (k : Int) : reverifyCalls 1 k = lemmaCalls k := Int.one_mul k

theorem reverifyCalls_mono_branches {b1 b2 k : Int} (hk : 0 <= k) (hb : b1 <= b2) :
    reverifyCalls b1 k <= reverifyCalls b2 k := Int.mul_le_mul_of_nonneg_right hb hk

theorem reverifyCalls_mono_pairs {b k1 k2 : Int} (hb : 0 <= b) (hk : k1 <= k2) :
    reverifyCalls b k1 <= reverifyCalls b k2 := Int.mul_le_mul_of_nonneg_left hk hb

theorem reverifyCalls_add_branches (b1 b2 k : Int) :
    reverifyCalls (b1 + b2) k = reverifyCalls b1 k + reverifyCalls b2 k := Int.add_mul b1 b2 k

theorem callSavings_eq_mul (b k : Int) : callSavings b k = (b - 1) * k := by
  unfold callSavings
  rw [Int.sub_mul b 1 k, Int.one_mul]

theorem callSavings_nonneg {b k : Int} (hb : 1 <= b) (hk : 0 <= k) : 0 <= callSavings b k := by
  rw [callSavings_eq_mul]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hb) hk

theorem lemmaCalls_le_reverify {b k : Int} (hb : 1 <= b) (hk : 0 <= k) :
    lemmaCalls k <= reverifyCalls b k :=
  Int.le_of_sub_nonneg (callSavings_nonneg hb hk)

theorem callSavings_single_branch (k : Int) : callSavings 1 k = 0 := by
  rw [callSavings_eq_mul, Int.sub_self, Int.zero_mul]

theorem callSavings_zero_pairs (b : Int) : callSavings b 0 = 0 := by
  rw [callSavings_eq_mul, Int.mul_zero]

theorem callSavings_mono_branches {b1 b2 k : Int} (hk : 0 <= k) (hb : b1 <= b2) :
    callSavings b1 k <= callSavings b2 k := by
  rw [callSavings_eq_mul, callSavings_eq_mul]
  exact Int.mul_le_mul_of_nonneg_right (Int.sub_le_sub_right hb 1) hk

theorem callSavings_mono_pairs {b k1 k2 : Int} (hb : 1 <= b) (hk : k1 <= k2) :
    callSavings b k1 <= callSavings b k2 := by
  rw [callSavings_eq_mul, callSavings_eq_mul]
  exact Int.mul_le_mul_of_nonneg_left hk (Int.sub_nonneg_of_le hb)

theorem auditGap_nonneg_of_le {budget steps : Int} (h : steps <= budget) : 0 <= auditGap budget steps :=
  Int.sub_nonneg_of_le h

theorem auditGap_mono_budget {b1 b2 s : Int} (h : b1 <= b2) : auditGap b1 s <= auditGap b2 s :=
  Int.sub_le_sub_right h s

theorem auditGap_anti_steps {b s1 s2 : Int} (h : s1 <= s2) : auditGap b s2 <= auditGap b s1 := by
  unfold auditGap
  rw [@Int.sub_eq_add_neg b s2, @Int.sub_eq_add_neg b s1]
  exact Int.add_le_add_left (Int.neg_le_neg h) b

end FolioSharedLemmaCount
