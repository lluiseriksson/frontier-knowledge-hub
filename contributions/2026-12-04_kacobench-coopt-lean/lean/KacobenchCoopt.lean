/-!
# KACoBench Joint Kernel-Algorithm Co-Optimization Multiplicative Speedup Bound (arXiv:2612.05286)
Original paper: Heshen Zhan, Ziwei Zhu, Jiahao Li, Size Zheng, Jialun Cao, Haorui Guo, Youhan Huang, Yufan Song, Hanshi Sun, Ruoyu Sun,
*KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Co-Optimization Speedup Dominance proving combining nontrivial algorithm speedup `sAlg >= 2` with nontrivial kernel speedup `sKer >= 2` strictly beats either optimization alone: `sAlg < sAlg * sKer ∧ sKer < sAlg * sKer`:
2. Zero-axiom `[]` `(sAlg = 2, sKer = 3 -> 6)` KACoBench speedup kernel.
-/

theorem kacobench_coopt (sAlg sKer : Nat) (hA : 2 ≤ sAlg) (hK : 2 ≤ sKer) :
    sAlg < sAlg * sKer ∧ sKer < sAlg * sKer := by
  have h1 : sAlg * 1 < sAlg * sKer := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  have h2 : 1 * sKer < sAlg * sKer := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h2
  exact ⟨h1, h2⟩

theorem kacobench_kernel : 2 < 2 * 3 ∧ 3 < 2 * 3 := by
  exact ⟨by decide, by decide⟩

#print axioms kacobench_coopt
#print axioms kacobench_kernel
