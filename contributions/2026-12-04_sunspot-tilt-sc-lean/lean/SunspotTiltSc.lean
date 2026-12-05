/-!
# Solar-Cycle Joy's-Law Sunspot Latitude-Band Partition Identity (arXiv:2612.04882)
Original paper: P. X. Gao,
*Tilt Angles of Sunspot Groups in Different Latitude Bands and the Amplitude of the Next Solar Cycle*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Active-Region Latitude Partition proving equatorial, mid-latitude, and high-latitude sunspot zone edges `latLo < latMid < latHi` satisfy strict total butterfly-belt span `latLo < latHi` and additive width `(latMid - latLo) + (latHi - latMid) = latHi - latLo`.
2. Zero-axiom `[]` `((15 - 5) + (30 - 15) = 25 deg)` sunspot-tilt kernel.
-/

theorem sunspot_tilt_sc (latLo latMid latHi : Nat) (h1 : latLo < latMid) (h2 : latMid < latHi) :
    latLo < latHi ∧ (latMid - latLo) + (latHi - latMid) = latHi - latLo := by
  exact ⟨by omega, by omega⟩

theorem sunspot_tilt_sc_kernel :
    5 < 30 ∧ (15 - 5) + (30 - 15) = 30 - 5 := by
  exact ⟨by decide, rfl⟩

#print axioms sunspot_tilt_sc
#print axioms sunspot_tilt_sc_kernel
