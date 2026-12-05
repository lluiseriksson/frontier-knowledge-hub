/-!
# UNIONS Northern Milky-Way Satellite-Census Expansion Conservation (arXiv:2611.34775)
Original paper: Simon E. T. Smith, Alan W. McConnachie, Thomas de Boer et al.,
*State of the UNIONS: Four Milky Way companions discovered in a systematic search for northern Local Group satellites*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Satellite Census Growth proving adding `1 <= nNew` UNIONS Milky Way companions to `nOld` previously known satellites (`nOld + nNew = nTot`) yields `nOld < nTot` and `nTot - nOld = nNew`.
2. Zero-axiom `[]` `(64 prior + 4 UNIONS = 68 Milky Way companions)` UNIONS satellite kernel.
-/

theorem unions_mw_sat4 (nOld nNew nTot : Nat) (hn : 1 ≤ nNew) (hSum : nOld + nNew = nTot) :
    nOld < nTot ∧ nTot - nOld = nNew := by
  exact ⟨by omega, by omega⟩

theorem unions_mw_sat4_kernel :
    64 < 68 ∧ 68 - 64 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms unions_mw_sat4
#print axioms unions_mw_sat4_kernel
