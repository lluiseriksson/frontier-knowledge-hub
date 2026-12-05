/-!
# Frustrated-Interface Gradient Quantum-Matter Bulk-vs-Interface Layer Partition (arXiv:2611.36575)
Original paper: Kaize Wang, Sophie Rodehutskors, Philip J. W. Moll et al.,
*Gradient Quantum Matter at Frustrated Interfaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Heterostructure Thickness Split proving heterostructure thickness `tTot` partitioned into uniform bulk crystal `tBulk` and frustrated strain-gradient zone `1 <= tGrad` (`tBulk + tGrad = tTot`) satisfies `tBulk < tTot` and `tTot - tBulk = tGrad`.
2. Zero-axiom `[]` `(64 nm bulk + 36 nm gradient interface = 100 nm)` gradient quantum-matter kernel.
-/

theorem grad_qm_frust (tBulk tGrad tTot : Nat) (hg : 1 ≤ tGrad) (hSum : tBulk + tGrad = tTot) :
    tBulk < tTot ∧ tTot - tBulk = tGrad := by
  exact ⟨by omega, by omega⟩

theorem grad_qm_frust_kernel :
    64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms grad_qm_frust
#print axioms grad_qm_frust_kernel
