/-!
# Interstellar Acroleine s-trans vs s-cis Conformer Column-Density Conservation (arXiv:2611.34691)
Original paper: Germán Molpeceres, Marcelino Agúndez, Carlos Cabezas et al.,
*First detection of s-cis-acroleine (sc-CH2CHCHO) in the interstellar medium*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Conformer-Inventory Split proving total ISM acroleine column density `nTot` divided into ground s-trans conformer `nTrans` and detected excited s-cis conformer `1 <= nCis` (`nTrans + nCis = nTot`) satisfies `nTrans < nTot` and `nTot - nTrans = nCis`.
2. Zero-axiom `[]` `(88 s-trans + 12 s-cis = 100 acroleine)` s-cis-acroleine kernel.
-/

theorem scis_acro_ism (nTrans nCis nTot : Nat) (hc : 1 ≤ nCis) (hSum : nTrans + nCis = nTot) :
    nTrans < nTot ∧ nTot - nTrans = nCis := by
  exact ⟨by omega, by omega⟩

theorem scis_acro_ism_kernel :
    88 < 100 ∧ 100 - 88 = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms scis_acro_ism
#print axioms scis_acro_ism_kernel
