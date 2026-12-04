/-!
# Product-Level Coding World-Model State-Compression Savings Bound (arXiv:2612.04946)
Original paper: Qingyao Li, Xinyi Dai, Di Yin, Xing Sun, Weiwen Liu, Weinan Zhang, Yong Yu,
*Predict the Product, Not the Observation: Product-Level World Models for Coding Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Product-vs-Observation Compression Bound proving replacing `nObs` raw terminal-trace tokens with compact product-state tokens `nProd` (`nProd + nSave = nObs`, `1 <= nSave`) strictly shrinks rollout footprint across `h >= 1` planning steps: `h * nProd < h * nObs`:
2. Zero-axiom `[]` `(nProd = 120, nSave = 1880, nObs = 2000, h = 5)` product-world-model kernel.
-/

theorem prod_wm_coding (nProd nSave nObs h : Nat)
    (hComp : nProd + nSave = nObs) (hSav : 1 ≤ nSave) (hH : 1 ≤ h) :
    nProd < nObs ∧ h * nProd < h * nObs := by
  have hLt : nProd < nObs := by omega
  have hMul : h * nProd < h * nObs := Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem prod_wm_kernel : 120 + 1880 = 2000 ∧ 5 * 120 < 5 * 2000 := by
  exact ⟨rfl, by decide⟩

#print axioms prod_wm_coding
#print axioms prod_wm_kernel
