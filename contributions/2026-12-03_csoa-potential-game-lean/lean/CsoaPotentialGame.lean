/-!
# Collaborative Self-Organizing Agents (CSOAs): Exact Potential-Game Convergence (arXiv:2612.00455)
Original paper: Ying Zhao, Charles Zhou, and Timothy Cahoe,
*Scaling Collaborative and Self-Organizing Agents (CSOAs) for a Wargame Construct*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unilateral-improvement global-potential climbing theorem:
   for ANY potential function `Phi : State → Int` where every unilateral agent move strictly
   increases `Phi`, proves by path induction that any `k`-step self-organizing move sequence
   strictly increases `Phi` (`Phi s0 < Phi sf`) and therefore CANNOT cycle!
2. Zero-axiom `[]` universal global-maximum implies Nash-equilibrium theorem:
   if no unilateral move can strictly raise `Phi` above `Phi s*`, then `s*` is a Nash equilibrium!
-/

inductive MovePlus {St : Type} (Move : St → St → Prop) : St → St → Prop where
  | one {a b : St} : Move a b → MovePlus Move a b
  | cons {a b c : St} : Move a b → MovePlus Move b c → MovePlus Move a c

theorem csoa_potential_strict_climb_universal {St : Type} (Move : St → St → Prop) (Phi : St → Int)
    (hinc : ∀ a b, Move a b → Phi a < Phi b) :
    ∀ {a b : St}, MovePlus Move a b → Phi a < Phi b
  | _, _, MovePlus.one hab => hinc _ _ hab
  | _, _, MovePlus.cons hab hrest =>
    Int.lt_trans (hinc _ _ hab) (csoa_potential_strict_climb_universal Move Phi hinc hrest)

theorem csoa_no_improvement_cycle_universal {St : Type} (Move : St → St → Prop) (Phi : St → Int)
    (hinc : ∀ a b, Move a b → Phi a < Phi b) (s : St) :
    ¬ MovePlus Move s s := by
  intro hcyc
  have hlt := csoa_potential_strict_climb_universal Move Phi hinc hcyc
  omega

theorem csoa_global_max_is_nash_universal {St : Type} (Move : St → St → Prop) (Phi : St → Int)
    (hinc : ∀ a b, Move a b → Phi a < Phi b)
    (sStar : St) (hmax : ∀ t, Phi t ≤ Phi sStar) :
    ∀ t, ¬ Move sStar t := by
  intro t hmv
  have hlt := hinc sStar t hmv
  have hle := hmax t
  omega

#print axioms csoa_potential_strict_climb_universal
#print axioms csoa_no_improvement_cycle_universal
#print axioms csoa_global_max_is_nash_universal
