/-
  arXiv:2612.10781 — Visuomotor Reweighting Amplification & Trap Probability Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace VisuomotorReweightingTrap

def wEffNum (a g : Int) : Int := a * g
def wEffDen (s a g : Int) : Int := (s - a) * s + a * g
def trapNum (k hExec : Int) : Int := if _ : k <= hExec - 1 then 0 else k - (hExec - 1)

theorem w_eff_surplus_identity (s a g : Int) :
    wEffNum a g * s - a * wEffDen s a g = a * ((s - a) * (g - s)) := by
  unfold wEffNum wEffDen
  have hl : a * g * s - a * ((s - a) * s + a * g) =
      (a * g * s - a * (a * g)) - a * ((s - a) * s) := by
    rw [Int.mul_add a ((s - a) * s) (a * g), Int.add_comm (a * ((s - a) * s)) (a * (a * g)), ← Int.sub_sub]
  have h1 : a * g * s - a * (a * g) = a * ((s - a) * g) := by
    rw [Int.mul_assoc a g s, Int.mul_comm g s, ← Int.mul_assoc a s g, ← Int.mul_assoc a a g]
    rw [← Int.sub_mul, ← Int.mul_sub a s a, Int.mul_assoc a (s - a) g]
  have h2 : a * ((s - a) * g) - a * ((s - a) * s) = a * ((s - a) * (g - s)) := by
    rw [← Int.mul_sub, ← Int.mul_sub]
  rw [hl, h1, h2]

theorem w_eff_surplus_pos {s a g : Int} (ha : 0 < a) (has : a < s) (hgs : s < g) :
    0 < wEffNum a g * s - a * wEffDen s a g := by
  rw [w_eff_surplus_identity]
  exact Int.mul_pos ha (Int.mul_pos (Int.sub_pos.mpr has) (Int.sub_pos.mpr hgs))

theorem w_eff_surplus_nonneg {s a g : Int} (ha : 0 <= a) (has : a <= s) (hgs : s <= g) :
    0 <= wEffNum a g * s - a * wEffDen s a g := by
  rw [w_eff_surplus_identity]
  exact Int.mul_nonneg ha (Int.mul_nonneg (Int.sub_nonneg.mpr has) (Int.sub_nonneg.mpr hgs))

theorem w_eff_zero_alpha (g : Int) : wEffNum 0 g = 0 := by
  exact Int.zero_mul g

theorem w_eff_den_zero_alpha (s g : Int) : wEffDen s 0 g = s * s := by
  unfold wEffDen
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem w_eff_full_alpha (s g : Int) : wEffDen s s g = s * g := by
  unfold wEffDen
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem w_eff_neutral_gamma (s a : Int) : wEffDen s a s = s * s := by
  unfold wEffDen
  rw [Int.sub_mul, Int.sub_add_cancel]

theorem w_eff_complement (s a g : Int) :
    wEffDen s a g - wEffNum a g = (s - a) * s := by
  unfold wEffDen wEffNum
  rw [Int.add_sub_cancel]

theorem w_eff_num_le_den {s a g : Int} (hs : 0 <= s) (has : a <= s) :
    wEffNum a g <= wEffDen s a g := by
  have hdiff : 0 <= wEffDen s a g - wEffNum a g := by
    rw [w_eff_complement]
    exact Int.mul_nonneg (Int.sub_nonneg.mpr has) hs
  exact Int.sub_nonneg.mp hdiff

theorem w_eff_den_pos {s a g : Int} (hs : 0 < s) (has : a < s) (ha : 0 <= a) (hg : 0 <= g) :
    0 < wEffDen s a g := by
  unfold wEffDen
  have h1 : 0 < (s - a) * s := Int.mul_pos (Int.sub_pos.mpr has) hs
  have h2 : 0 <= a * g := Int.mul_nonneg ha hg
  exact Int.add_pos_of_pos_of_nonneg h1 h2

theorem w_eff_num_nonneg {a g : Int} (ha : 0 <= a) (hg : 0 <= g) :
    0 <= wEffNum a g := by
  exact Int.mul_nonneg ha hg

theorem trap_num_nonneg (k hExec : Int) : 0 <= trapNum k hExec := by
  unfold trapNum
  by_cases h : k <= hExec - 1
  · rw [dite_eq_left h]
    exact Int.le_refl 0
  · rw [dite_eq_right h]
    have hlt : hExec - 1 < k := Int.not_le.mp h
    exact Int.sub_nonneg.mpr (Int.le_of_lt hlt)

theorem trap_num_le_k {k hExec : Int} (hk : 0 <= k) (hh : 1 <= hExec) :
    trapNum k hExec <= k := by
  unfold trapNum
  by_cases h : k <= hExec - 1
  · rw [dite_eq_left h]
    exact hk
  · rw [dite_eq_right h]
    exact Int.sub_le_self k (Int.sub_nonneg.mpr hh)

theorem trap_num_at_one {k : Int} (hk : 0 <= k) : trapNum k 1 = k := by
  unfold trapNum
  rw [Int.sub_self]
  by_cases h : k <= 0
  · have h0 : k = 0 := Int.le_antisymm h hk
    rw [h0, dite_eq_left (Int.le_refl 0)]
  · rw [dite_eq_right h, Int.sub_zero]

theorem trap_num_zero_horizon {k hExec : Int} (h : k + 1 <= hExec) :
    trapNum k hExec = 0 := by
  unfold trapNum
  have hle : k <= hExec - 1 := Int.le_sub_right_of_add_le h
  rw [dite_eq_left hle]

theorem trap_num_antitone {k h1 h2 : Int} (hh : h1 <= h2) :
    trapNum k h2 <= trapNum k h1 := by
  unfold trapNum
  by_cases c2 : k <= h2 - 1
  · rw [dite_eq_left c2]
    by_cases c1 : k <= h1 - 1
    · rw [dite_eq_left c1]
      exact Int.le_refl 0
    · rw [dite_eq_right c1]
      exact Int.sub_nonneg.mpr (Int.le_of_lt (Int.not_le.mp c1))
  · rw [dite_eq_right c2]
    have hlt2 : h2 - 1 < k := Int.not_le.mp c2
    have hhsub : h1 - 1 <= h2 - 1 := Int.sub_le_sub_right hh 1
    have hlt1 : h1 - 1 < k := Int.lt_of_le_of_lt hhsub hlt2
    have nc1 : ¬ (k <= h1 - 1) := Int.not_le.mpr hlt1
    rw [dite_eq_right nc1]
    exact Int.sub_le_sub_left hhsub k

theorem trap_num_zero_k {hExec : Int} (hh : 1 <= hExec) : trapNum 0 hExec = 0 := by
  exact trap_num_zero_horizon (by rw [Int.zero_add]; exact hh)

theorem frustum_width_nonneg {s m : Int} (hm : m + m <= s) :
    0 <= (s - m) - m := by
  rw [Int.sub_sub]
  exact Int.sub_nonneg.mpr hm

theorem frustum_width_pos {s m : Int} (hm : m + m < s) :
    0 < (s - m) - m := by
  rw [Int.sub_sub]
  exact Int.sub_pos.mpr hm

theorem frustum_zero_margin (s : Int) : (s - 0) - 0 = s := by
  rw [Int.sub_zero, Int.sub_zero]

end VisuomotorReweightingTrap
