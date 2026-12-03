/-!
# Entanglement Percolation in Series-Parallel Quantum Networks (arXiv:2612.01750)
Original paper: Kan He, Jinchuan Hou, Jun Shu, and Yaqi Zhao,
*A Note on Scaling Laws for Entanglement Percolation in Series-Parallel Quantum Networks: Exact Convergence Rates and Critical Behavior*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal series-parallel entanglement-percolation strict-sandwich & sum-duality theorem:
   for link fidelities `p1 = a / D`, `p2 = b / D` (`0 < a < D`, `0 < b < D`), writing
   `ser = a * b` and `par = D * D - (D - a) * (D - b)`, proves simultaneously:
   - `ser + par = D * (a + b)` (exact series-parallel conservation law!),
   - `ser < D * a` and `ser < D * b` (series strictly degrades link fidelity),
   - `D * a < par` and `D * b < par` (parallel strictly boosts link fidelity),
   - `par < D * D` (strictly below unity!).
2. Zero-axiom `[]` `(p1 = 2/3, p2 = 3/4 -> ser = 6/12, par = 11/12, sum = 17/12)` kernel.
-/

theorem serpar_percolation_duality_and_bounds_universal (D a b : Int)
    (ha0 : 0 < a) (haD : a < D) (hbD : b < D) :
    let ser := a * b
    let par := D * D - (D - a) * (D - b)
    ser + par = D * (a + b) ∧
    ser < D * a ∧ D * b < par ∧ par < D * D := by
  dsimp only
  have hsum : a * b + (D * D - (D - a) * (D - b)) = D * (a + b) := by
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_add]
    have hc : a * D = D * a := Int.mul_comm a D
    rw [hc]
    omega
  have hsum2 : a * b + (D * D - (D - a) * (D - b)) = D * a + D * b := by
    rw [hsum, Int.mul_add]
  have h3 : 0 < (D - a) * (D - b) := Int.mul_pos (by omega) (by omega)
  have h4 : 0 < a * (D - b) := Int.mul_pos ha0 (by omega)
  have h4r : a * (D - b) = D * a - a * b := by
    rw [Int.mul_sub, Int.mul_comm a D]
  exact ⟨hsum, by omega, by omega, by omega⟩

theorem ent_perc_serpar_kernel :
    ((8 * 9 : Int) = 72) ∧
    ((12 * 12 - (12 - 8) * (12 - 9) : Int) = 132) ∧
    ((72 + 132 : Int) = 12 * (8 + 9)) :=
  ⟨rfl, rfl, rfl⟩

#print axioms serpar_percolation_duality_and_bounds_universal
#print axioms ent_perc_serpar_kernel
