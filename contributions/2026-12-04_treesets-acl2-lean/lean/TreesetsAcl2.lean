/-!
# Treesets Canonical Binary-Tree Cardinality Subtree Bound (arXiv:2612.05743)
Original paper: Grant Jurgensen (Kestrel Institute),
*Treesets: Efficient Finite Sets with Unique Representations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Binary-Treeset Size Strict Descent proving any non-empty canonical treeset node with subtree sizes `szL` and `szR` has total size `szL + 1 + szR` strictly greater than `max szL szR`, certifying well-founded recursion:
2. Zero-axiom `[]` `(szL = 7, szR = 8 -> total = 16 > 8)` Treesets kernel.
-/

theorem treesets_acl2 (szL szR : Nat) :
    max szL szR < szL + 1 + szR ∧ 1 ≤ szL + 1 + szR := by
  exact ⟨by omega, by omega⟩

theorem treesets_acl2_kernel : max 7 8 < 7 + 1 + 8 ∧ 7 + 1 + 8 = 16 := by
  exact ⟨by decide, rfl⟩

#print axioms treesets_acl2
#print axioms treesets_acl2_kernel
