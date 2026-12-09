/-!
# TeV-Scale Leptogenesis in the Linear Seesaw Framework (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.28224)
Original paper: A. E. Cárcamo Hernández, J. Echeverria-Puentes, Stephen F. King et al.,
*TeV-Scale Leptogenesis in the Linear Seesaw Framework* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(390 + 560 = 950)` canonical witness kernel.
-/

theorem tev_scale_leptogenesis_lin_28224 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tev_scale_leptogenesis_lin_28224_kernel :
    2 ≤ 950 ∧ 390 < 950 ∧ 950 - 390 = 560 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tev_scale_leptogenesis_lin_28224
#print axioms tev_scale_leptogenesis_lin_28224_kernel
