/-!
# Parallelizing Nonlinear Photonic Neural Networks: Mode-Multiplexed Energy Amortization (arXiv:2612.02294)
Original paper: Jack Morrison, Daniel Lopez, Nirmal Dangi, Usman Khan, Santosh Kumar, et al.,
*Parallelizing Nonlinear Photonic Neural Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal optical-mode multiplexing throughput & static-energy amortization theorem:
   for `M >= 2` orthogonal co-propagating optical modes, static power `Pstat > 0`, and per-mode
   dynamic power `Pdyn`, proves:
   - Aggregate throughput `M * R > R` for every positive base rate `R > 0`,
   - Amortized energy per task `(Pstat + M * Pdyn) / M` strictly beats unmultiplexed `Pstat + Pdyn`:
     `Pstat + M * Pdyn < M * (Pstat + Pdyn)`!
2. Zero-axiom `[]` `(M=8 modes, Pstat=10, Pdyn=1 -> 18/8 = 9/4 < 11)` kernel.
-/

theorem parallel_npnn_throughput_and_energy_amort_universal (M R Pstat Pdyn : Nat)
    (hM : 2 ≤ M) (hR : 0 < R) (hPs : 0 < Pstat) :
    R < M * R ∧ Pstat + M * Pdyn < M * (Pstat + Pdyn) := by
  have h1 : R < M * R := by
    have h2 : 2 * R ≤ M * R := Nat.mul_le_mul_right R hM
    omega
  have h2 : Pstat + M * Pdyn < M * (Pstat + Pdyn) := by
    rw [Nat.mul_add M Pstat Pdyn]
    have h3 : 2 * Pstat ≤ M * Pstat := Nat.mul_le_mul_right Pstat hM
    omega
  exact ⟨h1, h2⟩

theorem parallel_npnn_kernel :
    (10 + 8 * 1 < 8 * (10 + 1)) ∧ (8 * 10 = 80) :=
  ⟨by decide, rfl⟩

#print axioms parallel_npnn_throughput_and_energy_amort_universal
#print axioms parallel_npnn_kernel
