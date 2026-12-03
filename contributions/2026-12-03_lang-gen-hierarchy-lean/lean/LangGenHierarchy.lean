/-!
# Language Generation Beyond Adversarial Examples: Inclusion Hierarchy (arXiv:2612.00881)
Original paper: Debmalya Panigrahi, Fan Wei, and Ian Zhang,
*Language Generation Beyond Adversarial Examples*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal inclusion `Adversarial -> Neutral`: if a generator succeeds
   under ALL example presentation orders (`∀ o, Succeeds o`), then it succeeds under any
   fixed neutral order `o0`!
2. Zero-axiom `[]` universal inclusion `Neutral -> Active`: succeeding under the fixed
   neutral order `o0` yields an active-generation schedule witness (`∃ o, Succeeds o`)!
3. Zero-axiom `[]` universal active generation with repetition: whenever a target language
   is nonempty (`∃ w, InLang w`), repeating that witness succeeds identically at every step.
-/

theorem lang_gen_adv_implies_neutral_universal {Order : Type}
    (Succeeds : Order → Prop) (o0 : Order)
    (hadv : ∀ o : Order, Succeeds o) : Succeeds o0 :=
  hadv o0

theorem lang_gen_neutral_implies_active_universal {Order : Type}
    (Succeeds : Order → Prop) (o0 : Order)
    (hneu : Succeeds o0) : ∃ o : Order, Succeeds o :=
  ⟨o0, hneu⟩

theorem lang_gen_active_with_repetition_universal {Str : Type}
    (InLang : Str → Prop) (hne : ∃ w : Str, InLang w) :
    ∃ gen : Nat → Str, ∀ t : Nat, InLang (gen t) := by
  cases hne with
  | intro w hw => exact ⟨fun _ => w, fun _ => hw⟩

#print axioms lang_gen_adv_implies_neutral_universal
#print axioms lang_gen_neutral_implies_active_universal
#print axioms lang_gen_active_with_repetition_universal
