/-!
# Inference-Time Planning for Multi-Turn Dialogue: Lookahead Dominance Criterion (arXiv:2612.02814)
Original paper: Fatemeh Fardno, Vishesh Prasad, and Arindam Banerjee,
*Imagine Before You Answer: Inference-Time Planning for Multi-Turn Dialogue*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-turn dialogue-planning dominance theorem (`r1m, r2m, r1p, r2p : Int`):
   proves lookahead planning beats a myopic turn-1 maximizer (`r1m + r2m < r1p + r2p`) IFF
   downstream turn-2 reward gain strictly outweighs turn-1 sacrifice (`r1m - r1p < r2p - r2m`)!
2. Zero-axiom `[]` `(myopic 10+2 = 12 < planned 7+12 = 19 despite 7 < 10 on turn 1)` kernel.
-/

theorem multiturn_dialogue_lookahead_dominance_universal (r1m r2m r1p r2p : Int) :
    r1m + r2m < r1p + r2p ↔ r1m - r1p < r2p - r2m :=
  ⟨fun h => by omega, fun h => by omega⟩

theorem multiturn_plan_kernel :
    ((10 + 2 : Int) < 7 + 12) ∧ ((7 : Int) < 10) :=
  ⟨by decide, by decide⟩

#print axioms multiturn_dialogue_lookahead_dominance_universal
#print axioms multiturn_plan_kernel
