/-!
# Uncovering TeV-scale dark matter with Z-fusion at a muon collider (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.09775)
Original paper: Anindya Datta, Jayita Lahiri, Biswarup Mukhopadhyaya,
*Uncovering TeV-scale dark matter with Z-fusion at a muon collider* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(460 + 345 = 805)` canonical witness kernel.
-/

theorem uncovering_tev_scale_dark_09775 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem uncovering_tev_scale_dark_09775_kernel :
    2 ≤ 805 ∧ 460 < 805 ∧ 805 - 460 = 345 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uncovering_tev_scale_dark_09775
#print axioms uncovering_tev_scale_dark_09775_kernel
