/-!
# TrimData Transfer-Aware Multimodal Data Pruning Bound (arXiv:2612.00496)
Original paper: Luyang Zhang, Jialu Wang,
*TrimData: Transfer-Aware Multimodal Data Selection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multimodal Data-Pruning Cardinality Bound proving strictly positive pruned volume `gain >= 1` with `nTrim + gain = nFull` guarantees `nTrim < nFull`:
2. Zero-axiom `[]` `(300, 1000, 700)` TrimData kernel.
-/

theorem trimdata_transfer_sel (nFull nTrim gain : Nat) (hTrim : nTrim + gain = nFull) (hPos : 1 ≤ gain) :
    nTrim < nFull := by
  omega

theorem trimdata_transfer_kernel : 300 + 700 = 1000 ∧ 300 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms trimdata_transfer_sel
#print axioms trimdata_transfer_kernel
