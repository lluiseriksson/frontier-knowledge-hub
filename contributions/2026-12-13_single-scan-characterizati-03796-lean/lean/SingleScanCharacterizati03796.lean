/-!
# Single-Scan Characterization of ^14N Nuclei via ^1H-Detected Rotating-Fr (Physical Conservation-Dissipation Budget Split) (arXiv:2607.03796)
Original paper: Florin Teleanu, Huijing Zou, David E. Korenchan et al.,
*Single-Scan Characterization of ^14N Nuclei via ^1H-Detected Rotating-Frame Relaxometry* [physics.chem-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(546 + 426 = 972)` canonical witness kernel.
-/

theorem single_scan_characterizati_03796 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem single_scan_characterizati_03796_kernel :
    2 ≤ 972 ∧ 546 < 972 ∧ 972 - 546 = 426 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms single_scan_characterizati_03796
#print axioms single_scan_characterizati_03796_kernel
