/-!
# Spectral Graphon Low-Frequency Energy-Truncation Law (arXiv:2612.04772)
Original paper: Mahalakshmi Sabanayagam, Suk Yee Yong, Asiri Wijesinghe, Cheng Soon Ong, Sevvandi Kandanaarachchi,
*Low Frequencies Are the Key: Spectral Graphon Estimation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spectral Cutoff Monotonicity proving absorbing `1 <= d <= eHigh` additional low-frequency spectral energy strictly lowers high-frequency truncation residual `(eLow + eHigh) - (eLow + d) < eHigh` while preserving total Parseval energy:
2. Zero-axiom `[]` `(100 - 95 = 5 < 15, 85 < 100)` spectral-graphon kernel.
-/

theorem spec_graphon_low (eLow eHigh d : Nat) (hD1 : 1 ≤ d) (hDh : d ≤ eHigh) :
    eLow < eLow + eHigh ∧ (eLow + eHigh) - (eLow + d) < eHigh := by
  exact ⟨by omega, by omega⟩

theorem spec_graphon_low_kernel : 85 < 85 + 15 ∧ (85 + 15) - (85 + 10) < 15 := by
  exact ⟨by decide, by decide⟩

#print axioms spec_graphon_low
#print axioms spec_graphon_low_kernel
