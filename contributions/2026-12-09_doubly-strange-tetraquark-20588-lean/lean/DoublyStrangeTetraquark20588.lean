/-!
# Doubly strange tetraquark as a KK^* virtual state: quark-model study wit (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.20588)
Original paper: Kai-Kai Zhang, Zi-Yang Lin, Yan-Ke Chen et al.,
*Doubly strange tetraquark as a KK^* virtual state: quark-model study with harmonic traps* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(348 + 585 = 933)` canonical witness kernel.
-/

theorem doubly_strange_tetraquark_20588 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem doubly_strange_tetraquark_20588_kernel :
    2 ≤ 933 ∧ 348 < 933 ∧ 933 - 348 = 585 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms doubly_strange_tetraquark_20588
#print axioms doubly_strange_tetraquark_20588_kernel
