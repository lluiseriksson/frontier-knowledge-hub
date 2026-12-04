/-!
# Quantum-Annealing CT Reconstruction: Qubit-Budget Bit-Precision Trade-Off (arXiv:2612.03117)
Original paper: Ao Wang, Yikuang Yuluo, Yujie Liu, Shuangyang Zhong, Shaoyu Wang, and Haijun Yu,
*High-Resolution and High-Precision CT Reconstruction Using Quantum Annealing under a Limited Qubit Budget*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal QUBO CT qubit-budget theorem (`Npix > 0`, `b1 < b2`, `b2 * Npix ≤ Qmax`):
   proves higher pixel intensity bit-depth strictly consumes more physical qubits
   `b1 * Npix < b2 * Npix` AND strictly trims spare annealing qubits `Qmax - b2 * Npix < Qmax - b1 * Npix`!
2. Zero-axiom `[]` `(Qmax = 5000, Npix = 500: 4-bit uses 2000 qubits vs 8-bit uses 4000 qubits)` kernel.
-/

theorem qubo_ct_qubit_budget_universal (b1 b2 Npix Qmax : Nat)
    (hN : 0 < Npix) (hb : b1 < b2) (hcap : b2 * Npix ≤ Qmax) :
    b1 * Npix < b2 * Npix ∧ Qmax - b2 * Npix < Qmax - b1 * Npix := by
  have hlt : b1 * Npix < b2 * Npix := Nat.mul_lt_mul_of_pos_right hb hN
  exact ⟨hlt, by omega⟩

theorem qubo_ct_qubits_kernel :
    (4 * 500 < 8 * 500) ∧ (5000 - 8 * 500 < 5000 - 4 * 500) :=
  ⟨by decide, by decide⟩

#print axioms qubo_ct_qubit_budget_universal
#print axioms qubo_ct_qubits_kernel
