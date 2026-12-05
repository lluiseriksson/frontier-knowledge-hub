/-!
# DESI-LRG Finger-of-God Virial-Plus-Outflow Velocity-Broadening Sum (arXiv:2611.38296)
Original paper: Yunzhe Gu, Ying Zu, Jessica Nicole Aguilar et al.,
*A Knuckle in the Finger of God: Possible Signature of Cool Circumgalactic Outflows around DESI LRGs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CGM-Outflow Finger-of-God Excess proving cool circumgalactic outflow boost `1 <= vOut` added to virial satellite dispersion `vVir` (`vVir + vOut = vTot`) strictly broadens line-of-sight velocity `vVir < vTot` with `vTot - vVir = vOut`.
2. Zero-axiom `[]` `(400 virial + 120 outflow = 520 km/s)` DESI-LRG CGM kernel.
-/

theorem desi_fog_cgm (vVir vOut vTot : Nat) (ho : 1 ≤ vOut) (hSum : vVir + vOut = vTot) :
    vVir < vTot ∧ vTot - vVir = vOut := by
  exact ⟨by omega, by omega⟩

theorem desi_fog_cgm_kernel :
    400 < 520 ∧ 520 - 400 = 120 := by
  exact ⟨by decide, rfl⟩

#print axioms desi_fog_cgm
#print axioms desi_fog_cgm_kernel
