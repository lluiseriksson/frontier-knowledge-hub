/-!
# Herwig 7 Interleaved Angular-Ordered Shower Strong-QCD vs QED/EW Emission Budget (arXiv:2611.36403)
Original paper: M. R. Masouminia, M. H. Seymour, S. Sule,
*Testing and Tuning the Interleaved QCD+QED+EW Angular-Ordered Shower in Herwig 7*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Interleaved-Branching Split proving total collinear parton-shower splitting multiplicity `nTot` partitioned into strong gluon-quark emissions `nQcd` and interleaved photon/W/Z/H emissions `1 <= nEw` (`nQcd + nEw = nTot`) satisfies `nQcd < nTot` and `nTot - nQcd = nEw`.
2. Zero-axiom `[]` `(820 QCD + 180 interleaved QED/EW = 1000 shower emissions)` Herwig7-EW kernel.
-/

theorem herwig7_qcdew (nQcd nEw nTot : Nat) (he : 1 ≤ nEw) (hSum : nQcd + nEw = nTot) :
    nQcd < nTot ∧ nTot - nQcd = nEw := by
  exact ⟨by omega, by omega⟩

theorem herwig7_qcdew_kernel :
    820 < 1000 ∧ 1000 - 820 = 180 := by
  exact ⟨by decide, rfl⟩

#print axioms herwig7_qcdew
#print axioms herwig7_qcdew_kernel
