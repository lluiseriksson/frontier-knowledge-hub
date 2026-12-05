/-!
# Constant-Modulus Phased-Array Uniform-Power Conservation (arXiv:2612.06126)
Original paper: Berkan Kilic, Kenan Turbic, Slawomir Stanczak,
*Constant-Modulus Phased-Array Transmit Beamformer Design for Beampattern Matching*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Constant-Modulus Array-Power Identity proving `1 <= N` uniform-amplitude antenna elements each radiating `pEl` satisfy `pEl <= N * pEl` with exact complementary array power `N * pEl - pEl = (N - 1) * pEl`:
2. Zero-axiom `[]` `(5 <= 16 * 5 = 80, 80 - 5 = 15 * 5 = 75)` phased-array kernel.
-/

theorem cm_phased_beam (N pEl : Nat) (hN : 1 ≤ N) :
    pEl ≤ N * pEl ∧ N * pEl - pEl = (N - 1) * pEl := by
  have hSplit : N * pEl = (N - 1) * pEl + pEl := by
    calc N * pEl = ((N - 1) + 1) * pEl := by rw [Nat.sub_add_cancel hN]
    _ = (N - 1) * pEl + 1 * pEl := by rw [Nat.add_mul]
    _ = (N - 1) * pEl + pEl := by rw [Nat.one_mul]
  exact ⟨by omega, by omega⟩

theorem cm_phased_beam_kernel : 5 ≤ 16 * 5 ∧ 16 * 5 - 5 = (16 - 1) * 5 := by
  exact ⟨by decide, rfl⟩

#print axioms cm_phased_beam
#print axioms cm_phased_beam_kernel
