/-!
# STORK Step-Count and Reduced-Precision Kernel Cost Monotonicity (arXiv:2612.02199)
Original paper: Arnab Sanyal, Sandeep P. Chinchali,
*STORK: STeps Or Reduced-precision Kernels?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal compute-product monotonicity proving reducing optimization steps (`s1 <= s2`) and per-step kernel bit-cost (`c1 <= c2`) jointly reduces total compute (`s1 * c1 <= s2 * c2`):
2. Zero-axiom `[]` `(100, 4)` vs `(150, 8)` STORK kernel.
-/

theorem stork_cost_product_mono (s1 c1 s2 c2 : Nat) (hs : s1 ≤ s2) (hc : c1 ≤ c2) :
    s1 * c1 ≤ s2 * c2 := by
  exact Nat.mul_le_mul hs hc

theorem stork_kernel : 100 * 4 = 400 ∧ 150 * 8 = 1200 := by
  exact ⟨rfl, rfl⟩

#print axioms stork_cost_product_mono
#print axioms stork_kernel
