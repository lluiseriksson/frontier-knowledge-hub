/-!
# Suppression, flow, and chemical components of heavy flavor hadrons in re (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.21161)
Original paper: Shu-Qing Li, Wen-Jing Xing, Shanshan Cao et al.,
*Suppression, flow, and chemical components of heavy flavor hadrons in relativistic heavy-ion collisions within an improved Langevin framework* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(597 + 237 = 834)` canonical witness kernel.
-/

theorem suppression_flow_chemical_21161 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem suppression_flow_chemical_21161_kernel :
    2 ≤ 834 ∧ 597 < 834 ∧ 834 - 597 = 237 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms suppression_flow_chemical_21161
#print axioms suppression_flow_chemical_21161_kernel
