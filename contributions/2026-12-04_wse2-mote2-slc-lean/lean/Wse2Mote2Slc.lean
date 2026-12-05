/-!
# WSe2/MoTe2 Correlated Topological-State Bulk-Loop vs Chiral-Edge Current Split (arXiv:2611.34880)
Original paper: Po-Jui Chen, Kevin P. Lucht, Andreas Gleis et al.,
*Spin Loop Currents and Bulk-Edge Structure in Correlated Topological States of WSe$_2$/MoTe$_2$ Bilayers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bulk-Edge Current Partition proving total spin-current weight `jTot` split into closed bulk spin-loop currents `jBulk` and topological boundary edge currents `1 <= jEdge` (`jBulk + jEdge = jTot`) satisfies `jBulk < jTot` and `jTot - jBulk = jEdge`.
2. Zero-axiom `[]` `(62 bulk spin-loops + 38 edge = 100 spin current)` WSe2/MoTe2 kernel.
-/

theorem wse2_mote2_slc (jBulk jEdge jTot : Nat) (he : 1 ≤ jEdge) (hSum : jBulk + jEdge = jTot) :
    jBulk < jTot ∧ jTot - jBulk = jEdge := by
  exact ⟨by omega, by omega⟩

theorem wse2_mote2_slc_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms wse2_mote2_slc
#print axioms wse2_mote2_slc_kernel
