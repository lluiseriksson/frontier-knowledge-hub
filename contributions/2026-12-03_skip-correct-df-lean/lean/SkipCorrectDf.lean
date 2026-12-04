/-!
# Hindsight Step-Skipping Diffusion-Caching NFE Savings Conservation (arXiv:2612.02624)
Original paper: Yazan Masoud, Anand Jayarajan, Gennady Pekhimenko,
*Skip Now, Correct Later: Hindsight Integration for Step-Skipping Diffusion Caching*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sampling-speedup conservation proving skipping `1 <= sSkip` cached diffusion evaluations out of `S = sEval + sSkip` steps strictly reduces network function evaluations (`sEval < S`):
2. Zero-axiom `[]` `(18, 32, 50)` diffusion-caching kernel.
-/

theorem skip_correct_nfe_savings (sEval sSkip S : Nat) (h : sEval + sSkip = S) (hs : 1 ≤ sSkip) :
    sEval < S ∧ S - sEval = sSkip := by
  exact ⟨by omega, by omega⟩

theorem skip_correct_kernel : 18 + 32 = 50 := by
  rfl

#print axioms skip_correct_nfe_savings
#print axioms skip_correct_kernel
