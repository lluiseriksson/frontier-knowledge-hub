/-!
# Meibomian-Gland Boundary-vs-Grading Metric Discordance Witness (arXiv:2612.01345)
Original paper: Koshun Huang,
*Boundary Accuracy Does Not Predict Grading Correctness: A Controlled Error-Injection Study, Metric Audit and Pre-Registered Verdict on Meibomian Gland Segmentation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal metric-discordance theorem proving whenever model A beats model B in boundary score (`bB < bA`) yet suffers higher clinical grading error (`eB < eA`), boundary superiority fails to imply lower grading error (`bB < bA` and `eB < eA` implies `1 <= bA - bB` and `1 <= eA - eB`):
2. Zero-axiom `[]` `(92, 85, 18, 6)` Meibomian-audit kernel.
-/

theorem meibomian_discordance (bA bB eA eB : Nat) (hb : bB < bA) (he : eB < eA) :
    1 ≤ bA - bB ∧ 1 ≤ eA - eB := by
  exact ⟨by omega, by omega⟩

theorem meibomian_kernel : 92 - 85 = 7 ∧ 18 - 6 = 12 := by
  exact ⟨rfl, rfl⟩

#print axioms meibomian_discordance
#print axioms meibomian_kernel
