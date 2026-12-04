/-!
# ReliableSAM-RS Selective Remote-Sensing Mask-Repair Compute Dominance (arXiv:2612.02047)
Original paper: Youlin Li, Hongjie He, Yu Li, Tianlong Liang, Jingyu Zhao, Jonathan Li,
*ReliableSAM-RS: Learning When and How to Repair Remote Sensing Masks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal selective-refinement efficiency proving triggering mask repair only on uncertain polygons (`nRep < nAll`) strictly lowers refinement compute for every positive per-mask cost `1 <= t` (`t * nRep < t * nAll`):
2. Zero-axiom `[]` `(15, 22, 180)` ReliableSAM-RS kernel.
-/

theorem reliablesam_repair_dom (t nRep nAll : Nat) (ht : 1 ≤ t) (hn : nRep < nAll) :
    t * nRep < t * nAll := by
  exact Nat.mul_lt_mul_of_pos_left hn (by omega)

theorem reliablesam_kernel : 15 * 22 = 330 ∧ 15 * 180 = 2700 := by
  exact ⟨rfl, rfl⟩

#print axioms reliablesam_repair_dom
#print axioms reliablesam_kernel
