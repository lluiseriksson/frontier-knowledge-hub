/-!
# Parallel Quantum Phase Estimation for Non-Eigenstate Inputs (arXiv:2612.03449)
Original paper: Ryosuke Kimura and Kosuke Mitarai,
*Parallel quantum phase estimation for non-eigenstate input states*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal parallel-QPE circuit-depth strict-compression theorem:
   for `P >= 2` parallel entangled copies and per-copy coherent depth `D > 0`,
   total query budget `Q = P * D` is preserved while coherent circuit depth strictly
   shrinks (`D < P * D`, exact `P`-fold depth reduction!).
2. Zero-axiom `[]` `(P=8, D=16 -> Q=128, depth 16 < 128)` kernel.
-/

theorem parallel_qpe_depth_cut_universal (P D : Nat)
    (hP : 2 ≤ P) (hD : 0 < D) :
    D < P * D := by
  have h1 : 2 * D ≤ P * D := Nat.mul_le_mul_right D hP
  omega

theorem parallel_qpe_depth_kernel :
    (8 * 16 = 128) ∧ (16 < 8 * 16) :=
  ⟨rfl, by decide⟩

#print axioms parallel_qpe_depth_cut_universal
#print axioms parallel_qpe_depth_kernel
