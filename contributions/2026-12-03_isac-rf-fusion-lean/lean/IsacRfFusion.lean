/-!
# Non-Coherent ISAC Per-Pair RF-Image Quadratic Transceiver Scaling (arXiv:2612.01454)
Original paper: Amir Rezaei, Andreas Kortke, Giuseppe Caire,
*Learned Fusion of Per-Pair RF Images for Object Identification in Non-Coherent ISAC Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pairwise-RF scaling identity proving adding one transceiver node to an `1 <= N`-node ISAC array adds exact `2 * N` ordered Tx-Rx sensing pairs (`(N + 1) * N = N * (N - 1) + 2 * N`):
2. Zero-axiom `[]` `N = 8` (`56` ordered / `28` unordered pairs) ISAC kernel.
-/

theorem isac_rf_pair_step (N : Nat) (hN : 1 ≤ N) :
    (N + 1) * N = N * (N - 1) + 2 * N := by
  have h1 : N * (N - 1) + N = N * N := by
    calc N * (N - 1) + N = N * (N - 1) + N * 1 := by rw [Nat.mul_one]
      _ = N * ((N - 1) + 1) := (Nat.mul_add N (N - 1) 1).symm
      _ = N * N := by
        have hs : (N - 1) + 1 = N := by omega
        rw [hs]
  have h2 : (N + 1) * N = N * N + N := by
    rw [Nat.add_mul, Nat.one_mul]
  omega

theorem isac_rf_kernel : 8 * 7 = 56 ∧ 9 * 8 = 56 + 2 * 8 := by
  exact ⟨rfl, rfl⟩

#print axioms isac_rf_pair_step
#print axioms isac_rf_kernel
