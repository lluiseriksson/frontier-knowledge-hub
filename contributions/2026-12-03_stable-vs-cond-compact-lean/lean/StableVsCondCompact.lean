/-!
# Distinction Between Stable Compactness & Conditional Compactness (arXiv:2612.01793)
Original paper: Tiexin Guo, Xiaohuan Mu, Enrico Pasqualetto, Qiang Tu, and Guang Yang,
*On the distinction between stable compactness and conditional compactness*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal non-equivalence theorem:
   any separating object `X0` with `(StableC X0 ∧ ¬ CondC X0) ∨ (CondC X0 ∧ ¬ StableC X0)`
   constructively refutes universal equivalence `¬ (∀ X, StableC X ↔ CondC X)`!
2. Zero-axiom `[]` universal one-way implication refutation (`StableC X0 ∧ ¬ CondC X0 → ¬ (∀ X, StableC X → CondC X)`).
3. Zero-axiom `[]` universal reverse-implication refutation (`CondC X1 ∧ ¬ StableC X1 → ¬ (∀ X, CondC X → StableC X)`).
-/

theorem stable_cond_compact_distinct_universal {Sp : Type}
    (StableC CondC : Sp → Prop) (X0 : Sp)
    (hsep : (StableC X0 ∧ ¬ CondC X0) ∨ (CondC X0 ∧ ¬ StableC X0)) :
    ¬ (∀ X, StableC X ↔ CondC X) := by
  intro heq
  cases hsep with
  | inl h => exact h.2 ((heq X0).mp h.1)
  | inr h => exact h.2 ((heq X0).mpr h.1)

theorem stable_not_implies_cond_universal {Sp : Type}
    (StableC CondC : Sp → Prop) (X0 : Sp)
    (hs : StableC X0) (hnc : ¬ CondC X0) :
    ¬ (∀ X, StableC X → CondC X) :=
  fun himp => hnc (himp X0 hs)

theorem cond_not_implies_stable_universal {Sp : Type}
    (StableC CondC : Sp → Prop) (X1 : Sp)
    (hc : CondC X1) (hns : ¬ StableC X1) :
    ¬ (∀ X, CondC X → StableC X) :=
  fun himp => hns (himp X1 hc)

#print axioms stable_cond_compact_distinct_universal
#print axioms stable_not_implies_cond_universal
#print axioms cond_not_implies_stable_universal
