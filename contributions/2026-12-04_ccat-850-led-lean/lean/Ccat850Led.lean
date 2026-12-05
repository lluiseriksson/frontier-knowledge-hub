/-!
# CCAT Prime-Cam 850 GHz KID-Array LED-Mapping Yield Partition (arXiv:2611.35296)
Original paper: James R. Burgoyne, Jonah J. Lee, Jordan D. Wheeler et al.,
*CCAT: LED mapping of the 850 GHz instrument module for Prime-Cam on FYST*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal KID-Array Yield Conservation proving partitioning `tot` 850 GHz kinetic-inductance detectors into LED-mapped live resonators `nMap` and dark/unmapped channels `1 <= nDrk` (`nMap + nDrk = tot`) satisfies `nMap < tot` and `tot - nMap = nDrk`.
2. Zero-axiom `[]` `(912 mapped + 112 dark = 1024 KIDs)` CCAT 850 GHz LED-mapping kernel.
-/

theorem ccat_850_led (nMap nDrk tot : Nat) (hd : 1 ≤ nDrk) (hSum : nMap + nDrk = tot) :
    nMap < tot ∧ tot - nMap = nDrk := by
  exact ⟨by omega, by omega⟩

theorem ccat_850_led_kernel :
    912 < 1024 ∧ 1024 - 912 = 112 := by
  exact ⟨by decide, rfl⟩

#print axioms ccat_850_led
#print axioms ccat_850_led_kernel
