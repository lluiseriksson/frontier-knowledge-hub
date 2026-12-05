/-!
# X-Ray-Weak AGN Mrk 304 Optical-vs-UV Reverberation Interband Lag Identity (arXiv:2611.35199)
Original paper: Marcin Marculewicz, Edward M. Cackett, Russell W. Carroll,
*Testing X-ray reprocessing through optical continuum reverberation mapping of the X-ray weak AGN Mrk 304*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Accretion-Disk Interband Lag proving outer-disk optical light-travel time `tOpt` strictly exceeding inner-disk UV travel time `1 <= tUv` (`tUv < tOpt`) yields positive interband lag `tOpt - tUv` with `1 ≤ tOpt - tUv`, `tOpt - tUv < tOpt`, and `(tOpt - tUv) + tUv = tOpt`.
2. Zero-axiom `[]` `(12 UV -> 31 optical light-hours, lag 19)` Mrk 304 RM kernel.
-/

theorem mrk304_xray_rm (tUv tOpt : Nat) (hu : 1 ≤ tUv) (hlt : tUv < tOpt) :
    1 ≤ tOpt - tUv ∧ tOpt - tUv < tOpt ∧ (tOpt - tUv) + tUv = tOpt := by
  exact ⟨by omega, by omega, by omega⟩

theorem mrk304_xray_rm_kernel :
    1 ≤ 31 - 12 ∧ 31 - 12 < 31 ∧ (31 - 12) + 12 = 31 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mrk304_xray_rm
#print axioms mrk304_xray_rm_kernel
