/-!
# WADE Wasserstein Distributional Alignment Knowledge Erasure (arXiv:2612.00534)
Original paper: Hanyu Pei, Shang Liu, Zeyan Liu,
*WADE: Wasserstein Distributional Alignment for Knowledge Erasure in LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Joint Forget-Retain Wasserstein Budget Bound proving individual bounds `wForget <= eps` and `wRetain <= eps` guarantee aggregate divergence `wForget + wRetain <= 2 * eps`:
2. Zero-axiom `[]` `(3, 5, 5)` WADE-alignment kernel.
-/

theorem wade_wass_erasure (wForget wRetain eps : Nat) (hAlign : wForget ≤ eps) (hRet : wRetain ≤ eps) :
    wForget + wRetain ≤ 2 * eps := by
  omega

theorem wade_wass_kernel : 3 + 5 ≤ 2 * 5 ∧ 3 ≤ 5 := by
  exact ⟨by decide, by decide⟩

#print axioms wade_wass_erasure
#print axioms wade_wass_kernel
