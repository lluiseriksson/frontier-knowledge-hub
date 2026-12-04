/-!
# VLT/MUSE H-Alpha Accreting-Protoplanet Census Rarity Partition (arXiv:2612.00183)
Original paper: Zhuhai Li, Ruobing Dong, Jun Hashimoto, Chen Xie, Haochang Jiang, Myriam Benisty,
*The Rarity of Accreting Protoplanets in the Full VLT/MUSE H$α$ Census*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rarity-census partition proving `nDet + nUpper = nDisk` with `nDet < nUpper` forces detections strictly below half of surveyed protoplanetary disks (`2 * nDet < nDisk`):
2. Zero-axiom `[]` `(3, 62, 65)` VLT/MUSE census kernel.
-/

theorem muse_proto_rarity_bound (nDet nUpper nDisk : Nat) (hsum : nDet + nUpper = nDisk) (hrare : nDet < nUpper) :
    2 * nDet < nDisk ∧ nDet ≤ nDisk := by
  exact ⟨by omega, by omega⟩

theorem muse_proto_kernel : 2 * 3 < 3 + 62 := by
  decide

#print axioms muse_proto_rarity_bound
#print axioms muse_proto_kernel
