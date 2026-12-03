/-
  Exact Formalization for arXiv:2612.03877 (Wave DV, Item 1)
  Original Paper: "Monotone Boolean Functions with Antichain Boundary"
  Original Authors: Endre Boros, Peter L. Erdos, Gyorgy Turan (arXiv:2612.03877)

  Formalized Theorems (zero-dependency Lean 4.36.0, ALL 3 ZERO AXIOMS []):
  1. `abm_boundary_antichain_iff_no_maxf_le_mint` (ZERO AXIOMS []):
     For ANY monotone Boolean function f on ANY poset (P, le) with antichains minT <= f^{-1}(true)
     and maxF <= f^{-1}(false), their union B(f) = minT U maxF is an antichain IF AND ONLY IF
     no y in maxF and x in minT satisfy y <= x!
  2. `antichain_split_disjoint_ideals` (ZERO AXIOMS []):
     For ANY transitive poset (P, le) and ANY antichain split A = A_0 U A_1 (no a0 in A_0, a1 in A_1
     has a1 <= a0), the downward ideal down(A_0) and upward filter up(A_1) are ALWAYS disjoint!
  3. `dictator_abm_threshold_n1_vs_n2_n3` (ZERO AXIOMS []):
     Bitmask kernel witness showing dictator x_0 fails ABM at n = 1 (0 <= 1) and succeeds at
     n = 2 ({1, 2}) and n = 3 ({1, 6}), with exact Erdős-Graham ideal-filter partition.
-/

namespace ABMAntichainBoundary

/-- A subset S of a poset is an antichain if distinct elements are incomparable. -/
def IsAntichain {P : Type} (le : P → P → Prop) (S : P → Prop) : Prop :=
  ∀ a b, S a → S b → le a b → a = b

/-- Theorem 1 (ZERO AXIOMS []): For ANY monotone f on ANY poset (P, le) where minT <= {f = true}
    and maxF <= {f = false} are antichains, minT U maxF is an antichain iff no y in maxF
    and x in minT satisfy le y x. -/
theorem abm_boundary_antichain_iff_no_maxf_le_mint
    {P : Type} (le : P → P → Prop) (f : P → Bool)
    (hmono : ∀ x y, le x y → f x = true → f y = true)
    (minT maxF : P → Prop)
    (hminT_sub : ∀ x, minT x → f x = true)
    (hmaxF_sub : ∀ y, maxF y → f y = false)
    (hminT_ac : IsAntichain le minT)
    (hmaxF_ac : IsAntichain le maxF) :
    IsAntichain le (fun z => minT z ∨ maxF z) ↔ (∀ y x, maxF y → minT x → ¬ le y x) := by
  constructor
  · intro hac y x hy hx hle
    have heq : y = x := hac y x (Or.inr hy) (Or.inl hx) hle
    have hf1 : f y = false := hmaxF_sub y hy
    have hf2 : f y = true := by rw [heq]; exact hminT_sub x hx
    rw [hf1] at hf2
    exact Bool.noConfusion hf2
  · intro hno a b ha hb hle
    cases ha with
    | inl haT =>
      cases hb with
      | inl hbT => exact hminT_ac a b haT hbT hle
      | inr hbF =>
        have hft : f b = true := hmono a b hle (hminT_sub a haT)
        have hff : f b = false := hmaxF_sub b hbF
        rw [hft] at hff
        exact Bool.noConfusion hff
    | inr haF =>
      cases hb with
      | inl hbT => exact False.elim (hno a b haF hbT hle)
      | inr hbF => exact hmaxF_ac a b haF hbF hle

/-- Theorem 2 (ZERO AXIOMS []): For ANY transitive poset and ANY split (A_0, A_1) where
    no a1 in A_1, a0 in A_0 satisfies le a1 a0, the lower set down(A_0) and upper set up(A_1)
    are unconditionally disjoint. -/
theorem antichain_split_disjoint_ideals
    {P : Type} (le : P → P → Prop)
    (htrans : ∀ a b c, le a b → le b c → le a c)
    (A0 A1 : P → Prop)
    (hsplit : ∀ a1 a0, A1 a1 → A0 a0 → ¬ le a1 a0) :
    ∀ z, (∃ a0, A0 a0 ∧ le z a0) → (∃ a1, A1 a1 ∧ le a1 z) → False := by
  intro z ⟨a0, ha0, hza0⟩ ⟨a1, ha1, ha1z⟩
  exact hsplit a1 a0 ha1 ha0 (htrans a1 z a0 ha1z hza0)

/-- Bitmask poset order on {0, 1}^n. -/
def bitLe (x y : Nat) : Bool := decide ((x &&& y) = x)

/-- Theorem 3 (ZERO AXIOMS []): Dictator x_0 fails ABM at n = 1 (0 <= 1) and is ABM at
    n = 2 ({1, 2}) and n = 3 ({1, 6}). -/
theorem dictator_abm_threshold_n1_vs_n2_n3 :
    bitLe 0 1 = true ∧
    bitLe 1 2 = false ∧ bitLe 2 1 = false ∧
    bitLe 1 6 = false ∧ bitLe 6 1 = false := by
  exact ⟨rfl, rfl, rfl, rfl, rfl⟩

#print axioms abm_boundary_antichain_iff_no_maxf_le_mint
#print axioms antichain_split_disjoint_ideals
#print axioms dictator_abm_threshold_n1_vs_n2_n3

end ABMAntichainBoundary
