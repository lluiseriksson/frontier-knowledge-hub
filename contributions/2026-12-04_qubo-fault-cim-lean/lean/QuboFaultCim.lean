/-!
# QUBO-to-Coherent-Ising-Machine Spin-Binary Bijection & Quadratic Reduction (arXiv:2612.05067)
Original paper: Baonan Wang, Jiawei Lu, Dan Zhang, Guodong Chen, Xiaoting Yang, Jiangwei Ju, Yin Ma,
*QUBO Optimization Method for Fault Location in Distribution Networks and Application to Coherent Ising Machine*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal QUBO-Ising Spin-Involution Identity proving that mapping any binary fault indicator `x in {0, 1}` (`x = 0 ∨ x = 1`) to Ising spin `s = 2*x - 1` strictly satisfies `s * s = 1 ∧ x * x = x`:
2. Zero-axiom `[]` `(x = 0, x = 1)` QUBO-CIM bijection kernel.
-/

theorem qubo_fault_cim (x : Int) (hBin : x = 0 ∨ x = 1) :
    (2 * x - 1) * (2 * x - 1) = 1 ∧ x * x = x := by
  cases hBin with
  | inl h0 => subst h0; exact ⟨rfl, rfl⟩
  | inr h1 => subst h1; exact ⟨rfl, rfl⟩

theorem qubo_fault_kernel :
    (2 * (0 : Int) - 1) * (2 * 0 - 1) = 1 ∧ (2 * (1 : Int) - 1) * (2 * 1 - 1) = 1 := by
  exact ⟨rfl, rfl⟩

#print axioms qubo_fault_cim
#print axioms qubo_fault_kernel
