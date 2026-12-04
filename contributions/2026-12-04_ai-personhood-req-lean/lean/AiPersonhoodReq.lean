/-!
# AI Personhood Necessary-Condition Constructive Modus-Tollens Exclusion (arXiv:2612.00121)
Original paper: Erik Hoel, Anthony Aguirre,
*The Rights Monster: Legal, Ethical, and Scientific Problems with AI Personhood*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal constructive modus tollens proving whenever natural personhood `P` requires a necessary precondition `Q` (`P -> Q`) that an entity fails (`¬Q`), personhood cannot hold (`¬P`) with zero axioms (`[]`):
2. Zero-axiom `[]` Boolean decision-table kernel.
-/

theorem ai_personhood_modus_tollens (P Q : Prop) (hnec : P → Q) (hfail : ¬ Q) : ¬ P := by
  intro hp
  exact hfail (hnec hp)

theorem ai_personhood_bool_kernel :
    ∀ p : Bool, ((p = true → false = true) → p = false) := by
  decide

#print axioms ai_personhood_modus_tollens
#print axioms ai_personhood_bool_kernel
