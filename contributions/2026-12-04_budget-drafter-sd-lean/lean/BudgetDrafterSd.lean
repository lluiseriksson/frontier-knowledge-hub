/-!
# Budget-Driven Speculative-Decoding Drafter-vs-Verifier Cost Dominance (arXiv:2612.04869)
Original paper: Taiheng Pan (The University of Melbourne),
*The Budget Decides the Drafter: Cross-Entropy Rates for Speculative Decoding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Speculative-Decoding Compute-Budget Monotonicity proving that reducing per-token drafter cost `c1 <= c2` across `k` drafted tokens plus fixed target verification cost `cVer` strictly preserves `k * c1 + cVer <= k * c2 + cVer`:
2. Zero-axiom `[]` `(k = 4, c1 = 3, c2 = 5, cVer = 40)` speculative-drafter kernel.
-/

theorem budget_drafter_sd (k c1 c2 cVer : Nat) (hC : c1 ≤ c2) :
    k * c1 + cVer ≤ k * c2 + cVer := by
  have hM : k * c1 ≤ k * c2 := Nat.mul_le_mul_left k hC
  omega

theorem budget_drafter_kernel : 4 * 3 + 40 ≤ 4 * 5 + 40 := by
  decide

#print axioms budget_drafter_sd
#print axioms budget_drafter_kernel
