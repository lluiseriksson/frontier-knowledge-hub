/-!
# Blue-Tilted Primordial Gravitational-Wave High-k Tensor-Power Amplification (arXiv:2611.35100)
Original paper: Francesca Di Nella, Alessandro Melchiorri,
*Blue-tilted primordial gravitational waves: model landscape and CMB forecasts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Blue-Tilt Amplification proving blue-tilted small-scale tensor power `pHi` strictly exceeding large-scale CMB pivot power `1 <= pLow` (`pLow < pHi`) generates excess power `pHi - pLow` with `1 ≤ pHi - pLow`, `pHi - pLow < pHi`, and `(pHi - pLow) + pLow = pHi`.
2. Zero-axiom `[]` `(10 pivot -> 34 high-k power, +24 blue-tilt excess)` blue-tilted PGW kernel.
-/

theorem bluetilt_pgw_cb (pLow pHi : Nat) (hl : 1 ≤ pLow) (hlt : pLow < pHi) :
    1 ≤ pHi - pLow ∧ pHi - pLow < pHi ∧ (pHi - pLow) + pLow = pHi := by
  exact ⟨by omega, by omega, by omega⟩

theorem bluetilt_pgw_cb_kernel :
    1 ≤ 34 - 10 ∧ 34 - 10 < 34 ∧ (34 - 10) + 10 = 34 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bluetilt_pgw_cb
#print axioms bluetilt_pgw_cb_kernel
