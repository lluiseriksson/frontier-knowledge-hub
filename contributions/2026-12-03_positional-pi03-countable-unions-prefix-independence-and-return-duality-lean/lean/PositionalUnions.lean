/-
  Countable Unions of Prefix-Independent Divergence Objectives:
  Constructive Shift Invariance, Countable-Union Prefix-Independence Closure
  & Bounded-Height Infinitely-Often Return Duality

  Original paper: Yixuan Sun (arXiv:2612.00953)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace PositionalUnions

/-- An integer-valued sequence `f : Nat → Int` diverges to `+∞`. -/
def Diverges (f : Nat → Int) : Prop :=
  ∀ B : Int, ∃ N : Nat, ∀ n : Nat, N ≤ n → B ≤ f n

/-- A sequence returns to height `≤ H` infinitely often. -/
def ReturnsIO (f : Nat → Int) (H : Int) : Prop :=
  ∀ N : Nat, ∃ n : Nat, N ≤ n ∧ f n ≤ H

/-- Prefix-independence of a play objective `W : (Nat → α) → Prop`. -/
def PrefixIndep {α : Type} (W : (Nat → α) → Prop) : Prop :=
  ∀ (k : Nat) (π : Nat → α), W π ↔ W (fun n => π (n + k))

/-- **Theorem 1 (Exact Prefix-Independence of Integer-Score Divergence):**
    For EVERY sequence `f : Nat → Int` and EVERY finite prefix shift `k : Nat`,
    `Diverges f ↔ Diverges (fun n => f (n + k))`. -/
theorem diverges_shift_iff (k : Nat) (f : Nat → Int) :
    Diverges f ↔ Diverges (fun n => f (n + k)) := by
  constructor
  · intro hf B
    rcases hf B with ⟨N, hN⟩
    refine ⟨N, fun n hn => hN (n + k) (Nat.le_trans hn (Nat.le_add_right n k))⟩
  · intro hf B
    rcases hf B with ⟨N, hN⟩
    refine ⟨N + k, fun n hn => ?_⟩
    have hsub : n - k + k = n := Nat.sub_add_cancel (Nat.le_trans (Nat.le_add_left k N) hn)
    have hge : N ≤ n - k := by omega
    have hval := hN (n - k) hge
    dsimp only at hval
    rw [hsub] at hval
    exact hval

/-- **Theorem 2 (Zero-Axiom Closure of Prefix-Independence Under Countable Unions):**
    For EVERY countable family `(W_i)_{i : Nat}` of prefix-independent objectives,
    the countable union `fun π => ∃ i, W i π` is strictly prefix-independent. -/
theorem countable_union_prefix_indep {α : Type} (W : Nat → (Nat → α) → Prop)
    (hW : ∀ i, PrefixIndep (W i)) :
    PrefixIndep (fun π => ∃ i, W i π) := by
  intro k π
  constructor
  · rintro ⟨i, hi⟩
    exact ⟨i, (hW i k π).mp hi⟩
  · rintro ⟨i, hi⟩
    exact ⟨i, (hW i k π).mpr hi⟩

/-- **Theorem 3 (Bounded-Height Return vs Divergence Duality for Countable Unions):**
    (a) If `f` returns to height `≤ H` infinitely often, then `f` does not diverge to `+∞`.
    (b) Consequently, if every component `f i` of a countable family returns to some fixed
        height `H i` infinitely often, NO component in the countable union diverges. -/
theorem bounded_height_return_blocks_divergence (f : Nat → Int) (H : Int)
    (hret : ReturnsIO f H) : ¬Diverges f := by
  intro hdiv
  rcases hdiv (H + 1) with ⟨N, hN⟩
  rcases hret N with ⟨n, hn, hle⟩
  have hge := hN n hn
  omega

theorem countable_return_blocks_union (F : Nat → Nat → Int) (H : Nat → Int)
    (hret : ∀ i, ReturnsIO (F i) (H i)) : ¬(∃ i, Diverges (F i)) := by
  rintro ⟨i, hi⟩
  exact bounded_height_return_blocks_divergence (F i) (H i) (hret i) hi

#print axioms diverges_shift_iff
#print axioms countable_union_prefix_indep
#print axioms bounded_height_return_blocks_divergence
#print axioms countable_return_blocks_union

end PositionalUnions
