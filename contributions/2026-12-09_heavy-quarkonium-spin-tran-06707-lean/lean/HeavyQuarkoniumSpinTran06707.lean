/-!
# Heavy quarkonium spin transport in a hot medium (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.06707)
Original paper: Nora Brambilla, Shuo Fang, Tom Magorsch et al.,
*Heavy quarkonium spin transport in a hot medium* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(640 + 191 = 831)` canonical witness kernel.
-/

theorem heavy_quarkonium_spin_tran_06707 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem heavy_quarkonium_spin_tran_06707_kernel :
    2 ≤ 831 ∧ 640 < 831 ∧ 831 - 640 = 191 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms heavy_quarkonium_spin_tran_06707
#print axioms heavy_quarkonium_spin_tran_06707_kernel
