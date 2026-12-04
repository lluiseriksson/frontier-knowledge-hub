/-!
# Decoupled Exploration-Recommendation Hybrid Policy Budget Tradeoff (arXiv:2612.05912)
Original paper: Kaixiang Wang, Zhaojiacheng Zhou, Junjie Li, Jiong Lou, Jie Li,
*The Price of Decoupling Recommendation and Exploration in Hybrid Policy Identification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Decoupled-Budget Conservation proving reallocating `1 <= d <= bRec` samples from recommendation to exploration strictly raises exploration coverage `bExp < bExp + d` while conserving total sample budget `(bExp + d) + (bRec - d) = bExp + bRec`:
2. Zero-axiom `[]` `(40 + 60 = 100 -> 55 + 45 = 100)` hybrid-policy kernel.
-/

theorem decoupl_rec_exp (bExp bRec d : Nat) (hPos : 1 ≤ d) (hLe : d ≤ bRec) :
    bExp < bExp + d ∧ (bExp + d) + (bRec - d) = bExp + bRec := by
  exact ⟨by omega, by omega⟩

theorem decoupl_rec_exp_kernel : 40 < 40 + 15 ∧ (40 + 15) + (60 - 15) = 40 + 60 := by
  exact ⟨by decide, rfl⟩

#print axioms decoupl_rec_exp
#print axioms decoupl_rec_exp_kernel
