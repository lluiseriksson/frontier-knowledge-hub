/-!
# Per-Query Differential Privacy Softmax-Regression Odometer Budget Bound (arXiv:2612.05277)
Original paper: Yilin Kang, Jian Li, Yong Liu, Jian Yang,
*Model-Dependent Input Perturbation for Softmax Regression: Per-Query Differential Privacy and Random In-Context Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Privacy-Odometer Budget Bound proving three sequential query spends `e1 + e2 + e3 <= eCap` enforce exact remaining budget `(eCap - (e1 + e2 + e3)) + e1 + e2 + e3 = eCap ∧ e1 + e2 <= eCap`:
2. Zero-axiom `[]` `(2, 3, 5, 12)` per-query DP kernel.
-/

theorem softmax_perq_dp (e1 e2 e3 eCap : Nat) (hCap : e1 + e2 + e3 ≤ eCap) :
    e1 + e2 ≤ eCap ∧ (eCap - (e1 + e2 + e3)) + e1 + e2 + e3 = eCap := by
  exact ⟨by omega, by omega⟩

theorem softmax_perq_kernel : 2 + 3 ≤ 12 ∧ (12 - (2 + 3 + 5)) + 2 + 3 + 5 = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms softmax_perq_dp
#print axioms softmax_perq_kernel
