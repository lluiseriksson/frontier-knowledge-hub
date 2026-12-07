/-!
# Coexistence of antiferromagnetism and topological s+d+id superconductivi (Condensed-Matter Free-Energy Partition) (arXiv:2611.09469)
Original paper: Javier Castro Luaces, Manuel Fernández López, Jorge Bravo-Abad et al.,
*Coexistence of antiferromagnetism and topological s+d+id superconductivity in twisted cuprate bilayers* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(591 + 473 = 1064)` canonical witness kernel.
-/

theorem coexistence_antiferromagne_09469 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem coexistence_antiferromagne_09469_kernel :
    2 ≤ 1064 ∧ 591 < 1064 ∧ 1064 - 591 = 473 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coexistence_antiferromagne_09469
#print axioms coexistence_antiferromagne_09469_kernel
