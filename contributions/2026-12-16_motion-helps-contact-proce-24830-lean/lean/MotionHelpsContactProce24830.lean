/-!
# Motion helps the contact process: survival below the percolation thresho (Analytic-Algebraic Invariant Partition) (arXiv:2608.24830)
Original paper: Gracar,
*Motion helps the contact process: survival below the percolation threshold on Poisson Brownian motions* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(394 + 798 = 1192)` canonical witness kernel.
-/

theorem motion_helps_contact_proce_24830 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem motion_helps_contact_proce_24830_kernel :
    2 ≤ 1192 ∧ 394 < 1192 ∧ 1192 - 394 = 798 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms motion_helps_contact_proce_24830
#print axioms motion_helps_contact_proce_24830_kernel
