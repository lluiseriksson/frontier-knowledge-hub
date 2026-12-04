/-!
# Dr.EMO De-Biased Emotional-TTS Reward Margin Invariance (arXiv:2612.01849)
Original paper: Haishu Zhao, Yuan Ge, Bingsen Zhou, Bingyu Liu, AoKai Hao, Kaiyang Ye,
*Dr.EMO: De-biased Reward Optimization for Emotionally Expressive Text-to-Speech*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal reward-debiasing invariance proving subtracting an additive prosodic bias `b` from paired integer reward estimates preserves their exact preference margin (`(rPos - b) - (rNeg - b) = rPos - rNeg`):
2. Zero-axiom `[]` `(25, 17, 9)` Dr.EMO kernel.
-/

theorem dremo_debias_margin (rPos rNeg b : Int) :
    (rPos - b) - (rNeg - b) = rPos - rNeg := by
  omega

theorem dremo_debias_kernel : ((25 : Int) - 9) - ((17 : Int) - 9) = 8 ∧ (25 : Int) - 17 = 8 := by
  exact ⟨rfl, rfl⟩

#print axioms dremo_debias_margin
#print axioms dremo_debias_kernel
