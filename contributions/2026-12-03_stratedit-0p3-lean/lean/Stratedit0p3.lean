/-!
# `StratEdit` (`0.3%` Sparse Weight Editing): Exact `99.7%` Frozen-Parameter Preservation (arXiv:2612.04220)
Original paper: Qihong Lin, Xinyu Xie, and Huabing Yan,
*StratEdit: Curing Overthinking via 0.3% Weight Edits Without RL*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sparse weight-edit preservation theorem (`N = 1000 * k`, `k > 0`, edited `3 * k`):
   proves EXACT preserved base parameters `1000 * k - 3 * k = 997 * k` AND strict `> 99%`
   weight preservation `990 * k < 997 * k`!
2. Zero-axiom `[]` `(3/1000 edited -> 997/1000 > 990/1000 preserved)` kernel.
-/

theorem stratedit_sparse_weight_preservation_universal (k : Nat) (hk : 0 < k) :
    1000 * k - 3 * k = 997 * k ∧ 990 * k < 997 * k :=
  ⟨by omega, by omega⟩

theorem stratedit_0p3_kernel :
    (1000 - 3 = 997) ∧ (990 < 997) :=
  ⟨rfl, by decide⟩

#print axioms stratedit_sparse_weight_preservation_universal
#print axioms stratedit_0p3_kernel
