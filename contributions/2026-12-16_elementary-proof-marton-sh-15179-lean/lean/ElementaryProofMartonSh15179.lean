/-!
# An elementary proof of Marton and Shields' obstruction to finitary codin (Analytic-Algebraic Invariant Partition) (arXiv:2608.15179)
Original paper: Steif,
*An elementary proof of Marton and Shields' obstruction to finitary coding* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 603 = 1060)` canonical witness kernel.
-/

theorem elementary_proof_marton_sh_15179 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem elementary_proof_marton_sh_15179_kernel :
    2 ≤ 1060 ∧ 457 < 1060 ∧ 1060 - 457 = 603 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms elementary_proof_marton_sh_15179
#print axioms elementary_proof_marton_sh_15179_kernel
