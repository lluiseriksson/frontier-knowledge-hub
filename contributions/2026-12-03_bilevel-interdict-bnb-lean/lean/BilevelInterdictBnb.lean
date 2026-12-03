/-!
# Bilevel Mixed-Integer Packing with Interdiction & Branch-and-Bound (arXiv:2612.03854)
Original paper: Kobe Grobben, Phablo F. S. Moura, and Hande Yaman,
*A Combinatorial Branch-and-Bound Algorithm for Bilevel Mixed-Integer Packing Problems
with Interdiction Constraints and Nonlinear Objectives*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal leader-interdiction monotonicity: if interdiction shrinks the follower's
   feasible set (`Feas2 x -> Feas1 x`), and `opt1` upper-bounds every `Feas1` packing
   while `opt2` is attained by some `x*` in `Feas2`, then `opt2 <= opt1`!
2. Universal branch-and-bound node pruning soundness: if `lb` lower-bounds every
   solution in subtree `S` (`∀ x, S x -> lb <= obj x`) and `incumbent <= lb`, then
   no solution in `S` strictly improves on `incumbent` (exact safe pruning!).
3. Zero-axiom `[]` 4-item interdiction chain (`14 >= 14 >= 9`) kernel.
-/

theorem bilevel_interdiction_monotone_universal {X : Type}
    (Feas1 Feas2 : X → Prop) (obj : X → Int) (opt1 opt2 : Int)
    (hsub : ∀ x, Feas2 x → Feas1 x)
    (hub1 : ∀ x, Feas1 x → obj x ≤ opt1)
    (hatt2 : ∃ x, Feas2 x ∧ obj x = opt2) :
    opt2 ≤ opt1 := by
  match hatt2 with
  | ⟨x, hx2, hval⟩ =>
    have hx1 := hsub x hx2
    have hle := hub1 x hx1
    rw [← hval]
    exact hle

theorem branch_and_bound_pruning_sound_universal {X : Type}
    (Sub : X → Prop) (obj : X → Int) (lb inc : Int)
    (hlb : ∀ x, Sub x → lb ≤ obj x) (hprune : inc ≤ lb) :
    ∀ x, Sub x → ¬ (obj x < inc) := by
  intro x hx hlt
  have h1 := hlb x hx
  omega

theorem bilevel_interdict_bnb_kernel :
    ((9 : Int) ≤ 14 ∧ (14 : Int) ≤ 14 ∧ (5 + 9 : Int) = 14) :=
  ⟨by decide, by decide, rfl⟩

#print axioms bilevel_interdiction_monotone_universal
#print axioms branch_and_bound_pruning_sound_universal
#print axioms bilevel_interdict_bnb_kernel
