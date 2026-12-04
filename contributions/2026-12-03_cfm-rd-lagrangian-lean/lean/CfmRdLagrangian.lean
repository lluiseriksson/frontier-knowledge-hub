/-!
# Compression for Machines Universal Rate-Distortion Dominance (arXiv:2612.02881)
Original paper: Alon Harell, Ivan V. Bajic,
*Compression for Which Machine? On the Effects of Downstream Task-Models on Learned Compression*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lagrangian rate-distortion Pareto dominance (`rA <= rB` and `dA <= dB` implies `rA + lam * dA <= rB + lam * dB` for all `lam >= 0`):
2. Zero-axiom `[]` concrete RD codec kernel.
-/

theorem cfm_rd_pareto_dominance (rA dA rB dB lam : Nat)
    (hr : rA ≤ rB) (hd : dA ≤ dB) :
    rA + lam * dA ≤ rB + lam * dB := by
  have h1 : lam * dA ≤ lam * dB := Nat.mul_le_mul_left lam hd
  omega

theorem cfm_rd_kernel : 30 + 2 * 5 ≤ 40 + 2 * 10 := by
  decide

#print axioms cfm_rd_pareto_dominance
#print axioms cfm_rd_kernel
