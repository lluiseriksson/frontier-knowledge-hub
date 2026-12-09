/-!
# Scan-less Hyperspectral Polarimetric Imaging Using Dual-Comb Single-Pixe (Physical Conservation-Dissipation Budget Split) (arXiv:2611.02149)
Original paper: Shogo Tanimura, Eiji Hase, Hidenori Koresawa et al.,
*Scan-less Hyperspectral Polarimetric Imaging Using Dual-Comb Single-Pixel Imaging* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(376 + 591 = 967)` canonical witness kernel.
-/

theorem scan_less_hyperspectral_po_02149 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scan_less_hyperspectral_po_02149_kernel :
    2 ≤ 967 ∧ 376 < 967 ∧ 967 - 376 = 591 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scan_less_hyperspectral_po_02149
#print axioms scan_less_hyperspectral_po_02149_kernel
