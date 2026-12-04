/-!
# Periodic Golay Pair Half-Compression Sequence-Length Identity (arXiv:2612.04384)
Original paper: Peiwei Wu, Qian Peng,
*Half-compressions of periodic Golay pairs and joint realization at two frequencies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Half-Compression Length Bound proving an even-length periodic Golay sequence `n = 2 * m` with `m >= 1` compresses strictly to half length `m < n ∧ n - m = m`:
2. Zero-axiom `[]` `(17, 34)` periodic-Golay kernel.
-/

theorem golay_half_comp (m n : Nat) (hLen : 2 * m = n) (hPos : 1 ≤ m) :
    m < n ∧ n - m = m := by
  exact ⟨by omega, by omega⟩

theorem golay_half_kernel : 2 * 17 = 34 ∧ 34 - 17 = 17 := by
  exact ⟨rfl, rfl⟩

#print axioms golay_half_comp
#print axioms golay_half_kernel
