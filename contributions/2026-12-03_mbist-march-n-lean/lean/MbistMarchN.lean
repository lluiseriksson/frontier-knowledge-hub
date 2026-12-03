/-!
# Automated UVM–Tessent `MBIST` Co-Verification: March-Algorithm Linear Complexity (arXiv:2612.02992)
Original paper: Do Ngoc Tiep, Cao Ngoc Thanh Do, Luu Danh Minh, Baby Manu, and Grinschgl Johannes,
*Bridging UVM and Tessent: An Automated Co-Verification Framework for MBIST Designs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MBIST March-sweep complexity theorem (`T = k * N`, `N > 0`, `k1 < k2`):
   proves strict linear test-cycle scaling `k1 * N < k2 * N` AND exact incremental MBIST cycles
   `k2 * N - k1 * N = (k2 - k1) * N`!
2. Zero-axiom `[]` `(N = 65536 words: March 6N < March C- 10N by 4 * 65536 cycles)` kernel.
-/

theorem mbist_march_linear_cycles_universal (k1 k2 N : Nat)
    (hN : 0 < N) (hk : k1 < k2) :
    k1 * N < k2 * N ∧ k2 * N - k1 * N = (k2 - k1) * N :=
  ⟨Nat.mul_lt_mul_of_pos_right hk hN, (Nat.mul_sub_right_distrib k2 k1 N).symm⟩

theorem mbist_march_n_kernel :
    (6 * 65536 < 10 * 65536) ∧ (10 * 65536 - 6 * 65536 = (10 - 6) * 65536) :=
  ⟨by decide, rfl⟩

#print axioms mbist_march_linear_cycles_universal
#print axioms mbist_march_n_kernel
