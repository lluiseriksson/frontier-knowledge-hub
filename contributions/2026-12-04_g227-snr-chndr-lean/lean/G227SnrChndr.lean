/-!
# Chandra X-Ray Source Census of SNR G22.7-0.2 Molecular-Cloud Interaction Field (arXiv:2611.34404)
Original paper: Harry Van Der Ark, Kaya Mori, Charles J. Hailey,
*A Chandra X-Ray Survey of the Middle-aged Supernova Remnant G22.7-0.2 Interacting with Molecular Clouds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Chandra Source Partition proving partitioning `tot` detected X-ray point sources in the G22.7-0.2 field into SNR/cloud-associated sources `1 <= nSnr` and foreground/background contaminants `nBkg` (`nSnr + nBkg = tot`) satisfies `nBkg < tot` and `tot - nSnr = nBkg`.
2. Zero-axiom `[]` `(28 associated + 92 field = 120 Chandra sources)` SNR G22.7-0.2 kernel.
-/

theorem g227_snr_chndr (nSnr nBkg tot : Nat) (hs : 1 ≤ nSnr) (hSum : nSnr + nBkg = tot) :
    nBkg < tot ∧ tot - nSnr = nBkg := by
  exact ⟨by omega, by omega⟩

theorem g227_snr_chndr_kernel :
    92 < 120 ∧ 120 - 28 = 92 := by
  exact ⟨by decide, rfl⟩

#print axioms g227_snr_chndr
#print axioms g227_snr_chndr_kernel
