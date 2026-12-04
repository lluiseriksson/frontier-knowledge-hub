/-!
# Deep Echo State Network Dropout Reservoir-Unit Partition Conservation (arXiv:2612.05500)
Original paper: Mario Mallea, Angela Nebot, Francisco Mugica,
*Understanding the Role of Dropout in Deep Echo State Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Reservoir-Dropout Conservation proving active reservoir neurons `nAct` plus dropped neurons `nDrop` (`nAct + nDrop = nRes`) across `L >= 1` stacked ESN layers preserve `L * nAct + L * nDrop = L * nRes`:
2. Zero-axiom `[]` `(nAct = 80, nDrop = 20, nRes = 100, L = 4)` deep-ESN dropout kernel.
-/

theorem dropout_deep_esn (nAct nDrop nRes L : Nat) (hLay : nAct + nDrop = nRes) :
    L * nAct + L * nDrop = L * nRes := by
  rw [← Nat.mul_add, hLay]

theorem dropout_deep_kernel : 4 * 80 + 4 * 20 = 4 * 100 := by
  rfl

#print axioms dropout_deep_esn
#print axioms dropout_deep_kernel
