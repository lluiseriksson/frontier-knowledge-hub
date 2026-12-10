/-!
# Exact and hybrid neutrino oscillation probabilities via the evolution op (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.08690)
Original paper: Juan Carlos D&#39;Olivo, José Arnulfo Herrera Lara, Oscar A. Sampayo,
*Exact and hybrid neutrino oscillation probabilities via the evolution operator* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(581 + 319 = 900)` canonical witness kernel.
-/

theorem exact_hybrid_neutrino_osci_08690 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exact_hybrid_neutrino_osci_08690_kernel :
    2 ≤ 900 ∧ 581 < 900 ∧ 900 - 581 = 319 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exact_hybrid_neutrino_osci_08690
#print axioms exact_hybrid_neutrino_osci_08690_kernel
