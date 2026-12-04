/-!
# What-and-Where Side-Decoupled Vision-Language Dual-Branch Dimension Identity (arXiv:2612.02243)
Original paper: Jinghua Hou, Zhe Liu, Yuxiang Lu, Zhenya Yang, Hengshuang Zhao,
*What and Where: Side-Decoupled Language-Image Pre-Training*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal decoupled-embedding additivity proving concatenating positive semantic (`1 <= dWhat`) and spatial (`1 <= dWhere`) side branches strictly enlarges representation width beyond either branch (`dWhat < dWhat + dWhere ∧ dWhere < dWhat + dWhere`):
2. Zero-axiom `[]` `(512, 256, 768)` What-and-Where kernel.
-/

theorem whatwhere_branch_dim (dWhat dWhere : Nat) (h1 : 1 ≤ dWhat) (h2 : 1 ≤ dWhere) :
    dWhat < dWhat + dWhere ∧ dWhere < dWhat + dWhere := by
  exact ⟨by omega, by omega⟩

theorem whatwhere_kernel : 512 + 256 = 768 := by
  rfl

#print axioms whatwhere_branch_dim
#print axioms whatwhere_kernel
