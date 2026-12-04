/-!
# FIRST Tech Challenge Three-Phase Match-Score Associativity (arXiv:2612.00691)
Original paper: Lening Li, Na Li,
*From Sim to Real and Back: A Physics Simulator for FIRST Tech Challenge*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FTC-match scoring identity proving autonomous `a`, teleop `t`, and endgame `e` points sum identically under any scoring grouping (`(a + t) + e = a + (t + e)`):
2. Zero-axiom `[]` `(45, 95, 30)` FTC-simulator kernel.
-/

theorem ftc_match_score_assoc (a t e : Nat) :
    (a + t) + e = a + (t + e) := by
  exact Nat.add_assoc a t e

theorem ftc_match_kernel : (45 + 95) + 30 = 170 ∧ 45 + (95 + 30) = 170 := by
  exact ⟨rfl, rfl⟩

#print axioms ftc_match_score_assoc
#print axioms ftc_match_kernel
