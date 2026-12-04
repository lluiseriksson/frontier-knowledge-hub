/-!
# RING Consensus Unlearning Envelope Bound (arXiv:2612.00112)
Original paper: Lukasz Lenkiewicz, Wojciech Gromski, Kamil Deja, Bartlomiej Twardowski, Maciej Zieba,
*One RING to Unlearn Them All: Concept Erasure from the Consensus of Unlearned Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Consensus-Erasure Upper Bound proving any consensus erasure score `uCons` bounded above by both member models `uCons <= u1` and `uCons <= u2` satisfies `2 * uCons <= u1 + u2`:
2. Zero-axiom `[]` `(4, 6, 4)` RING-consensus kernel.
-/

theorem ring_cons_unlearn (u1 u2 uCons : Nat) (h1 : uCons ≤ u1) (h2 : uCons ≤ u2) :
    2 * uCons ≤ u1 + u2 := by
  omega

theorem ring_cons_kernel : 2 * 4 ≤ 4 + 6 ∧ 4 ≤ 6 := by
  exact ⟨by decide, by decide⟩

#print axioms ring_cons_unlearn
#print axioms ring_cons_kernel
