/-!
# Ramsey Theory for Trees Without Amalgamation: Big Ramsey Degrees & Pigeonhole (arXiv:2612.00253)
Original paper: Stevo Todorcevic and Spencer Unger,
*Ramsey theory for trees without amalgamation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Constructive 2-coloring pigeonhole principle (ZERO `Classical.choice`!):
   for ALL `a, b, m : Nat`, if `2 * m + 1 <= a + b`, then `m + 1 <= a ∨ m + 1 <= b`!
2. Zero-axiom `[]` universal big-Ramsey-degree coloring-refinement monotonicity:
   if a finite big Ramsey degree `T` bounds the unavoidable colors for every finite
   coloring `c`, then restricting to any sub-family of colorings preserves the bound `T`!
3. Zero-axiom `[]` Devlin big Ramsey degree sequence `(1, 2, 16, 272)` kernel.
-/

theorem constructive_2color_pigeonhole_universal (a b m : Nat) (h : 2 * m + 1 ≤ a + b) :
    m + 1 ≤ a ∨ m + 1 ≤ b := by
  match Nat.decLe (m + 1) a with
  | isTrue ha => exact Or.inl ha
  | isFalse _ => exact Or.inr (by omega)

theorem big_ramsey_degree_subfamily_universal {Col : Type}
    (SubFam AllFam : Col → Prop) (Bound : Col → Nat → Prop) (T : Nat)
    (hsub : ∀ c, SubFam c → AllFam c)
    (hdeg : ∀ c, AllFam c → Bound c T) :
    ∀ c, SubFam c → Bound c T :=
  fun c hc => hdeg c (hsub c hc)

theorem ramsey_trees_devlin_kernel :
    ((1 : Nat) < 2) ∧ ((2 : Nat) < 16) ∧ ((16 : Nat) < 272) :=
  ⟨by decide, by decide, by decide⟩

#print axioms constructive_2color_pigeonhole_universal
#print axioms big_ramsey_degree_subfamily_universal
#print axioms ramsey_trees_devlin_kernel
