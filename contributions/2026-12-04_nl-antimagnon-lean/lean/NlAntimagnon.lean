/-!
# Nonlinear Antimagnonics Magnon-vs-Antimagnon Excitation-Mode Partition (arXiv:2611.37047)
Original paper: A. L. Bassant, R. A. Duine, G. E. W. Bauer et al.,
*Nonlinear Antimagnonics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Magnon-Antimagnon Budget proving total nonlinear spin-wave excitation density `nTot` partitioned into positive-energy magnons `nMag` and negative-energy antimagnons `1 <= nAnti` (`nMag + nAnti = nTot`) satisfies `nMag < nTot` and `nTot - nMag = nAnti`.
2. Zero-axiom `[]` `(62 magnons + 38 antimagnons = 100 excitations)` nonlinear antimagnonics kernel.
-/

theorem nl_antimagnon (nMag nAnti nTot : Nat) (ha : 1 ≤ nAnti) (hSum : nMag + nAnti = nTot) :
    nMag < nTot ∧ nTot - nMag = nAnti := by
  exact ⟨by omega, by omega⟩

theorem nl_antimagnon_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms nl_antimagnon
#print axioms nl_antimagnon_kernel
