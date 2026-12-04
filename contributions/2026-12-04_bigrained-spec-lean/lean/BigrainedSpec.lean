/-!
# Bi-Grained Self-Speculative Draft-Subnet Compute Savings (arXiv:2612.05672)
Original paper: Xinxin Zhang, Pu Zhao, Cheng Ji, Chao Wu,
*Beyond the Drafting Boundary: Bi-Grained Self-Speculative Decoding via Verifier-Aligned Draft Subnets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bi-Grained Subnet Compute Bound proving combined coarse+fine draft subnet cost `cCoarse + cFine < cFull` over `k >= 1` draft positions strictly beats full-model autoregressive drafting `k * (cCoarse + cFine) < k * cFull`:
2. Zero-axiom `[]` `(10 * (12 + 18) < 10 * 64)` bi-grained decoding kernel.
-/

theorem bigrained_spec (k cCoarse cFine cFull : Nat)
    (hK : 1 ≤ k) (hC : cCoarse + cFine < cFull) :
    k * (cCoarse + cFine) < k * cFull := by
  exact Nat.mul_lt_mul_of_pos_left hC (by omega)

theorem bigrained_spec_kernel : 10 * (12 + 18) < 10 * 64 ∧ 300 < 640 := by
  exact ⟨by decide, by decide⟩

#print axioms bigrained_spec
#print axioms bigrained_spec_kernel
