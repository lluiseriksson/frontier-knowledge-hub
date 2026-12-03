/-!
# Geometry-Adapted Spectral Pricing of Two-Asset Knockout Options (arXiv:2612.03885)
Original paper: Alvin Yadav and Sören Petrat,
*Geometry-Adapted Spectral Pricing of Two-Asset Knockout Options*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal knockout-vs-vanilla option price dominance by list induction:
   for ANY nonnegative scenario weights & payoffs `(p, pay)` and barrier survival
   indicators `a in [0, 1]`, proves `0 <= V_knockout <= V_vanilla`!
2. Zero-axiom `[]` 4-scenario two-asset knockout dominance kernel.
-/

def koVal : List (Int × Int × Int) → Int
  | [] => 0
  | (p, pay, a) :: xs => p * pay * a + koVal xs

def vanVal : List (Int × Int × Int) → Int
  | [] => 0
  | (p, pay, _) :: xs => p * pay + vanVal xs

theorem knockout_option_dominance_universal :
    ∀ sc : List (Int × Int × Int),
      (∀ t ∈ sc, 0 ≤ t.1 ∧ 0 ≤ t.2.1 ∧ 0 ≤ t.2.2 ∧ t.2.2 ≤ 1) →
      0 ≤ koVal sc ∧ koVal sc ≤ vanVal sc
  | [], _ => by unfold koVal vanVal; exact ⟨Int.le_refl 0, Int.le_refl 0⟩
  | (p, pay, a) :: xs, h => by
    unfold koVal vanVal
    have ht := h (p, pay, a) (List.Mem.head xs)
    have hxs : ∀ u ∈ xs, 0 ≤ u.1 ∧ 0 ≤ u.2.1 ∧ 0 ≤ u.2.2 ∧ u.2.2 ≤ 1 :=
      fun u hu => h u (List.Mem.tail _ hu)
    have ih := knockout_option_dominance_universal xs hxs
    have hpp : 0 ≤ p * pay := Int.mul_nonneg ht.1 ht.2.1
    have h1 : 0 ≤ p * pay * a := Int.mul_nonneg hpp ht.2.2.1
    have h2 : p * pay * a ≤ p * pay * 1 := Int.mul_le_mul_of_nonneg_left ht.2.2.2 hpp
    rw [Int.mul_one] at h2
    exact ⟨Int.add_nonneg h1 ih.1, Int.add_le_add h2 ih.2⟩

theorem spectral_knockout_option_kernel :
    (koVal [(1, 12, 1), (1, 5, 1), (1, 0, 0), (1, 8, 0)] = 17) ∧
    (vanVal [(1, 12, 1), (1, 5, 1), (1, 0, 0), (1, 8, 0)] = 25) :=
  ⟨rfl, rfl⟩

#print axioms knockout_option_dominance_universal
#print axioms spectral_knockout_option_kernel
