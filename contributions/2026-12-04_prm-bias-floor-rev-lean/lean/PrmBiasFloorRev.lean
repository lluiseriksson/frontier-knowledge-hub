/-!
# Imperfect Process-Reward Model Finite-Budget Ranking-Reversal Criterion (arXiv:2612.01277)
Original paper: Yunhe Li, Yuke Wang, Mengzhe Ruan, Hao Shi, Congliang Chen, Linqi Song,
*The Price of Imperfect Process Rewards: Bias Floors and Finite-Budget Reversals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PRM-reversal witness proving whenever a suboptimal policy's upward process-reward bias exceeds the true value gap (`rGood - rBad < b` with `rBad < rGood`), the biased PRM strictly reverses policy preference (`rGood < rBad + b`):
2. Zero-axiom `[]` `(80, 65, 22)` PRM-bias kernel.
-/

theorem prm_bias_reversal (rGood rBad b : Nat) (h1 : rBad < rGood) (h2 : rGood - rBad < b) :
    rGood < rBad + b := by
  omega

theorem prm_bias_kernel : 65 < 80 ∧ 80 < 65 + 22 := by
  exact ⟨by decide, by decide⟩

#print axioms prm_bias_reversal
#print axioms prm_bias_kernel
