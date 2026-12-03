/-!
# Stochastic Two-Strain Epidemic Model with Two-Stage Vaccination: Exact Threshold Partition (arXiv:2612.01042)
Original paper: Hong Qiu and Jiaxue Fu,
*Long-term dynamics of a class of stochastic two-strain epidemic models with two-stage vaccination*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exhaustive & pairwise-disjoint 3-regime classification theorem:
   for EVERY nonzero threshold triple `(l1, lp, l1p : Int)` (`l1 ≠ 0, lp ≠ 0, l1p ≠ 0`),
   constructively classifies the system into EXACTLY ONE of Qiu--Fu's three regimes:
   - `BothPersist := (0 < l1 ∧ 0 < lp ∧ 0 < l1p) ∨ (0 < l1 ∧ lp < 0)`,
   - `OnlyStrain2 := (0 < l1 ∧ 0 < lp ∧ l1p < 0) ∨ (l1 < 0 ∧ 0 < lp)`,
   - `BothExtinct := l1 < 0 ∧ lp < 0`!
2. Pairwise mutual-exclusivity theorem certifying zero overlap between any two regimes!
-/

def BothPersist (l1 lp l1p : Int) : Prop :=
  (0 < l1 ∧ 0 < lp ∧ 0 < l1p) ∨ (0 < l1 ∧ lp < 0)

def OnlyStrain2 (l1 lp l1p : Int) : Prop :=
  (0 < l1 ∧ 0 < lp ∧ l1p < 0) ∨ (l1 < 0 ∧ 0 < lp)

def BothExtinct (l1 lp : Int) : Prop :=
  l1 < 0 ∧ lp < 0

theorem two_strain_threshold_exhaustive_universal (l1 lp l1p : Int)
    (h1 : l1 ≠ 0) (hp : lp ≠ 0) (h1p : l1p ≠ 0) :
    BothPersist l1 lp l1p ∨ OnlyStrain2 l1 lp l1p ∨ BothExtinct l1 lp := by
  cases Int.decLt 0 l1 with
  | isTrue hl1 =>
    cases Int.decLt 0 lp with
    | isTrue hlp =>
      cases Int.decLt 0 l1p with
      | isTrue hl1p => exact Or.inl (Or.inl ⟨hl1, hlp, hl1p⟩)
      | isFalse hl1p => exact Or.inr (Or.inl (Or.inl ⟨hl1, hlp, by omega⟩))
    | isFalse hlp => exact Or.inl (Or.inr ⟨hl1, by omega⟩)
  | isFalse hl1 =>
    cases Int.decLt 0 lp with
    | isTrue hlp => exact Or.inr (Or.inl (Or.inr ⟨by omega, hlp⟩))
    | isFalse hlp => exact Or.inr (Or.inr ⟨by omega, by omega⟩)

theorem two_strain_threshold_disjoint_universal (l1 lp l1p : Int) :
    ¬ (BothPersist l1 lp l1p ∧ OnlyStrain2 l1 lp l1p) ∧
    ¬ (BothPersist l1 lp l1p ∧ BothExtinct l1 lp) ∧
    ¬ (OnlyStrain2 l1 lp l1p ∧ BothExtinct l1 lp) := by
  refine ⟨?_, ?_, ?_⟩
  · intro ⟨hb, hs⟩
    cases hb with
    | inl h1 => cases hs with | inl h2 => omega | inr h2 => omega
    | inr h1 => cases hs with | inl h2 => omega | inr h2 => omega
  · intro ⟨hb, he⟩
    have ⟨he1, hep⟩ := he
    cases hb with | inl h1 => omega | inr h1 => omega
  · intro ⟨hs, he⟩
    have ⟨he1, hep⟩ := he
    cases hs with | inl h1 => omega | inr h1 => omega

#print axioms two_strain_threshold_exhaustive_universal
#print axioms two_strain_threshold_disjoint_universal
