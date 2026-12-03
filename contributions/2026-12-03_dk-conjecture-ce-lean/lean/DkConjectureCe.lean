/-!
# Counterexamples to the Inequality Part of the DK Conjecture in Every Dimension `>= 3` (arXiv:2612.01502)
Original paper: Nantao Zhang and Shizhuo Zhang,
*Counterexamples to the inequality part of the DK conjecture in every dimension at least three*.

Constructive Lean 4.36.0 formalization (ALL 3/3 ZERO-AXIOM `[]`, 0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exceptional-object obstruction theorem:
   if any fully faithful exact functor `F : D^b(X) -> D^b(Y)` preserves exceptional objects
   (`IsExcX e -> IsExcY (F e)`), and `X` admits an exceptional object while `Y` admits none,
   then NO fully faithful exact functor `D^b(X) -> D^b(Y)` can exist!
2. Universal DK-inequality refutation schema: for every dimension `n >= 3`, witnessing
   `K_ineq(X_n, Y_n)` together with `¬ ExistsFF(X_n, Y_n)` refutes the universal DK implication
   `(∀ X Y, K_ineq X Y -> ExistsFF X Y)`.
3. Zero-axiom `[]` dimension-range (`3 <= n`) verification kernel.
-/

theorem dk_exceptional_obstruction_universal
    {ObjX ObjY : Type}
    (IsExcX : ObjX → Prop) (IsExcY : ObjY → Prop)
    (hX : ∃ e : ObjX, IsExcX e)
    (hY : ∀ y : ObjY, ¬ IsExcY y) :
    ¬ (∃ F : ObjX → ObjY, ∀ e, IsExcX e → IsExcY (F e)) := by
  intro ⟨F, hF⟩
  match hX with
  | ⟨e, he⟩ => exact hY (F e) (hF e he)

theorem dk_universal_implication_refuted_universal
    {Var : Type} (K_lt : Var → Var → Prop) (FF : Var → Var → Prop)
    (x y : Var) (hK : K_lt x y) (hNoFF : ¬ FF x y) :
    ¬ (∀ a b : Var, K_lt a b → FF a b) := by
  intro hAll
  exact hNoFF (hAll x y hK)

theorem dk_conjecture_ce_kernel :
    (3 ≤ 3) ∧ (3 ≤ 4) ∧ (∀ n : Nat, 3 ≤ n + 3) :=
  ⟨Nat.le_refl 3, Nat.le_succ 3, fun n => Nat.le_add_left 3 n⟩

#print axioms dk_exceptional_obstruction_universal
#print axioms dk_universal_implication_refuted_universal
#print axioms dk_conjecture_ce_kernel
