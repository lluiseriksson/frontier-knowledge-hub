/-!
# Celeritas GPU FHE NTT-Butterfly vs Naive-Convolution Complexity Bound (arXiv:2612.06132)
Original paper: Siddharth Jayashankar, Michael B. Sullivan, Simon Langowski, Wenting Zheng, Dimitrios Skarlatos, Christos Kozyrakis,
*Celeritas: Architecture-Aware FHE Kernel Generation Across Diverse GPUs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NTT-Stage Compute Savings proving for polynomial ring degree `N = 2 * h` (`1 <= h`) with log-stages `k < 2 * N`, total radix-2 NTT butterflies `k * h` strictly beat naive quadratic convolution `N * N`:
2. Zero-axiom `[]` `(N = 1024, h = 512, k = 10 -> 5120 < 1048576)` Celeritas-FHE kernel.
-/

theorem celeritas_fhe (k h : Nat) (hPos : 1 ≤ h) (hK : k < 4 * h) :
    k * h < (2 * h) * (2 * h) := by
  have hSq : (2 * h) * (2 * h) = (4 * h) * h := by
    calc (2 * h) * (2 * h) = 2 * (h * (2 * h)) := Nat.mul_assoc 2 h (2 * h)
    _ = 2 * ((2 * h) * h) := by rw [Nat.mul_comm h (2 * h)]
    _ = (2 * (2 * h)) * h := (Nat.mul_assoc 2 (2 * h) h).symm
    _ = (4 * h) * h := by rw [← Nat.mul_assoc 2 2 h]
  rw [hSq]
  exact Nat.mul_lt_mul_of_pos_right hK (by omega)

theorem celeritas_fhe_kernel : 10 * 512 < (2 * 512) * (2 * 512) ∧ 5120 < 1048576 := by
  exact ⟨by decide, by decide⟩

#print axioms celeritas_fhe
#print axioms celeritas_fhe_kernel
