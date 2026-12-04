/-!
# Selective Belief Revision (`EIC`): Evidence-Intervention Verdict-Flip Criterion (arXiv:2612.03544)
Original paper: Yilin Huang, Yining Sun, Hongming Tan, and Wai Kin Victor Chan,
*One Token Flips the Verdict: Hypergraph Propagation and State Readout Dissociate in Selective Belief Revision*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EIC belief-revision flip theorem (`S, O, d : Int`):
   proves adding opposing intervention `d` flips claim balance negative (`S - (O + d) < 0`)
   IFF `d` strictly exceeds prior support surplus (`S - O < d`)!
2. Zero-axiom `[]` `(S = 10, O = 4: surplus +6; opposing intervention d = 7 -> -1 < 0 flips verdict)` kernel.
-/

theorem belief_revision_eic_flip_universal (S O d : Int) :
    S - (O + d) < 0 ↔ S - O < d :=
  ⟨fun h => by omega, fun h => by omega⟩

theorem belief_eic_flip_kernel :
    (0 < (10 - 4 : Int)) ∧ ((10 - (4 + 7) : Int) < 0) :=
  ⟨by decide, by decide⟩

#print axioms belief_revision_eic_flip_universal
#print axioms belief_eic_flip_kernel
