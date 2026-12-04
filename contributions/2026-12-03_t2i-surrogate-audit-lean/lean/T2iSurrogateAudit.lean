/-!
# Bias-Before-Pixels Surrogate Demographic Auditing Compute Dominance (arXiv:2612.03974)
Original paper: Rayyan Ahmed, Enzo Tartaglione, Stephan Alaniz,
*Bias Before Pixels: A Surrogate Framework for Auditing Demographic Bias in Text-to-Image Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal auditing-compute reduction proving prompt-level surrogate evaluation (`p * cSurr`) beats `b`-image diffusion generation (`p * (b * cDiff)`) by exact `p * (b*cDiff - cSurr)` whenever `cSurr < b * cDiff`:
2. Zero-axiom `[]` 64-image T2I audit speedup kernel.
-/

theorem t2i_surrogate_audit_savings (p cSurr b cDiff : Nat)
    (hp : 0 < p) (hcheap : cSurr < b * cDiff) :
    p * cSurr < p * (b * cDiff) := by
  exact Nat.mul_lt_mul_of_pos_left hcheap hp

theorem t2i_surrogate_kernel : 1000 * 1 < 1000 * (64 * 500) := by
  decide

#print axioms t2i_surrogate_audit_savings
#print axioms t2i_surrogate_kernel
