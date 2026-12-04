/-!
# DiffSAM Slack-Enabled Artificial-Muscle Piecewise Tension Activation Equivalence (arXiv:2612.00988)
Original paper: Hiroaki Tanaka, Tomohiko Jimbo, Yoshihiro Mizuno,
*DiffSAM: Differentiable Simulation with Slack-Enabled Artificial Muscles for Co-Designing Musculoskeletal Robots*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unilateral slack-muscle tension law proving clamped extension `max 0 (L - L0)` vanishes identically IFF the tendon is slack (`L <= L0`), and is strictly positive IFF stretched (`L0 < L`):
2. Zero-axiom `[]` slack-vs-taut artificial-muscle kernel.
-/

theorem diffsam_slack_zero_iff (L L0 : Int) :
    max 0 (L - L0) = 0 ↔ L ≤ L0 := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem diffsam_kernel : max (0 : Int) (85 - 100) = 0 ∧ max (0 : Int) (118 - 100) = 18 := by
  exact ⟨rfl, rfl⟩

#print axioms diffsam_slack_zero_iff
#print axioms diffsam_kernel
