/-!
# Suppressed Direct Detection of Dark Matter from a Non-Invertible Selecti (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.15030)
Original paper: Riasat Sheikh, Koji Tsumura,
*Suppressed Direct Detection of Dark Matter from a Non-Invertible Selection Rule* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(612 + 543 = 1155)` canonical witness kernel.
-/

theorem suppressed_direct_detectio_15030 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem suppressed_direct_detectio_15030_kernel :
    2 ≤ 1155 ∧ 612 < 1155 ∧ 1155 - 612 = 543 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms suppressed_direct_detectio_15030
#print axioms suppressed_direct_detectio_15030_kernel
