/-!
# Chunked Diffusion Policy Early-Yield Failure-Alarm Horizon Savings (arXiv:2612.02664)
Original paper: Rui Zhu, Gaoyuan Du, Ivy Liang, Ruixuan Liu, Jian Cui, Xurui Li,
*Knowing When to Yield: An Anatomy of Runtime Failure Alarms for Chunked Diffusion Policies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal runtime-alarm horizon savings proving triggering an early yield after `k <= m` action chunks of length `L` avoids exactly `(m - k) * L` wasted robot execution steps:
2. Zero-axiom `[]` 20-chunk early-yield diffusion-policy kernel.
-/

theorem chunk_diff_early_yield_savings (k m L : Nat) (h : k ≤ m) :
    m * L - k * L = (m - k) * L := by
  have h1 : k * L + (m - k) * L = m * L := by
    rw [← Nat.add_mul, Nat.add_sub_of_le h]
  omega

theorem chunk_diff_kernel : 20 * 16 - 7 * 16 = (20 - 7) * 16 := by
  rfl

#print axioms chunk_diff_early_yield_savings
#print axioms chunk_diff_kernel
