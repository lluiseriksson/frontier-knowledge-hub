/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11463
  Diao et al. — CausalViT Pair Geometry Gap & Token Importance Drop
  (20 theorems, Init-only).
-/

namespace CausalVitPairGeometryDrop

def pairGap (muPos muNeg : Int) : Int := muPos - muNeg

def clampedDrop (cEmpty cM : Int) : Int :=
  if 0 <= cEmpty - cM then cEmpty - cM else 0

def budgetSum3 (k1 k2 k3 : Nat) : Nat := k1 + k2 + k3

theorem pairGap_pos {muPos muNeg : Int} (h : muNeg < muPos) : 0 < pairGap muPos muNeg :=
  Int.sub_pos_of_lt h

theorem pairGap_nonneg {muPos muNeg : Int} (h : muNeg <= muPos) : 0 <= pairGap muPos muNeg :=
  Int.sub_nonneg_of_le h

theorem pairGap_zero (mu : Int) : pairGap mu mu = 0 := Int.sub_self mu

theorem pairGap_shift (muPos muNeg s : Int) :
    pairGap (muPos + s) (muNeg + s) = pairGap muPos muNeg :=
  Int.add_sub_add_right muPos s muNeg

theorem pairGap_mono_pos {p1 p2 muNeg : Int} (h : p1 <= p2) :
    pairGap p1 muNeg <= pairGap p2 muNeg :=
  Int.sub_le_sub_right h muNeg

theorem pairGap_anti_neg {muPos n1 n2 : Int} (h : n1 <= n2) :
    pairGap muPos n2 <= pairGap muPos n1 :=
  Int.sub_le_sub_left h muPos

theorem clampedDrop_nonneg (cEmpty cM : Int) : 0 <= clampedDrop cEmpty cM := by
  unfold clampedDrop
  split
  · next h => exact h
  · exact Int.le_refl 0

theorem clampedDrop_ge_diff (cEmpty cM : Int) :
    cEmpty - cM <= clampedDrop cEmpty cM := by
  unfold clampedDrop
  split
  · exact Int.le_refl _
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem clampedDrop_eq_diff {cEmpty cM : Int} (h : cM <= cEmpty) :
    clampedDrop cEmpty cM = cEmpty - cM := by
  unfold clampedDrop
  split
  · rfl
  · next hn => exact absurd (Int.sub_nonneg_of_le h) hn

theorem clampedDrop_eq_zero {cEmpty cM : Int} (h : cEmpty <= cM) :
    clampedDrop cEmpty cM = 0 := by
  unfold clampedDrop
  split
  · next hnn => exact Int.le_antisymm (Int.sub_nonpos_of_le h) hnn
  · rfl

theorem clampedDrop_mono_empty {e1 e2 cM : Int} (h : e1 <= e2) :
    clampedDrop e1 cM <= clampedDrop e2 cM := by
  unfold clampedDrop
  have hsub : e1 - cM <= e2 - cM := Int.sub_le_sub_right h cM
  split
  · next h1 =>
    split
    · exact hsub
    · next hn2 => exact absurd (Int.le_trans h1 hsub) hn2
  · split
    · next h2 => exact h2
    · exact Int.le_refl 0

theorem clampedDrop_anti_m {cEmpty m1 m2 : Int} (h : m1 <= m2) :
    clampedDrop cEmpty m2 <= clampedDrop cEmpty m1 := by
  unfold clampedDrop
  have hsub : cEmpty - m2 <= cEmpty - m1 := Int.sub_le_sub_left h cEmpty
  split
  · next h1 =>
    split
    · exact hsub
    · next hn2 => exact absurd (Int.le_trans h1 hsub) hn2
  · split
    · next h2 => exact h2
    · exact Int.le_refl 0

theorem clampedDrop_shift (cEmpty cM s : Int) :
    clampedDrop (cEmpty + s) (cM + s) = clampedDrop cEmpty cM := by
  unfold clampedDrop
  rw [Int.add_sub_add_right cEmpty s cM]

theorem clampedDrop_zero_diag (c : Int) : clampedDrop c c = 0 := by
  unfold clampedDrop
  rw [Int.sub_self]
  rfl

theorem budgetSum3_le_mono {a1 a2 b1 b2 c1 c2 : Nat}
    (ha : a1 <= a2) (hb : b1 <= b2) (hc : c1 <= c2) :
    budgetSum3 a1 b1 c1 <= budgetSum3 a2 b2 c2 :=
  Nat.add_le_add (Nat.add_le_add ha hb) hc

theorem budgetSum3_symm12 (a b c : Nat) : budgetSum3 a b c = budgetSum3 b a c := by
  unfold budgetSum3
  rw [Nat.add_comm a b]

theorem budgetSum3_zero : budgetSum3 0 0 0 = 0 := rfl

theorem pairGap_sample : pairGap 8 2 = 6 := rfl

theorem clampedDrop_sample_pos : clampedDrop 9 4 = 5 := rfl

theorem clampedDrop_sample_zero : clampedDrop 4 9 = 0 := rfl

end CausalVitPairGeometryDrop
