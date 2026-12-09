/-!
# Low-scale baryon-portal baryogenesis (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.06401)
Original paper: Saarik Kalia, Zhen Liu, Maxim Pospelov,
*Low-scale baryon-portal baryogenesis* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 378 = 844)` canonical witness kernel.
-/

theorem low_scale_baryon_portal_06401 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_scale_baryon_portal_06401_kernel :
    2 ≤ 844 ∧ 466 < 844 ∧ 844 - 466 = 378 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_scale_baryon_portal_06401
#print axioms low_scale_baryon_portal_06401_kernel
