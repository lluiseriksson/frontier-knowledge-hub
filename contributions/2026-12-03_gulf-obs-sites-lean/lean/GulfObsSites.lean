/-!
# Arabian-Gulf Optical-Observatory Clear-Sky Majority Criterion (arXiv:2612.01553)
Original paper: Wathela Alhassan, Tomasz Bulik, Nidhal Guessoum,
*Dark Sands, Clear Skies: A Satellite-Based Search for Optical Observatory Sites across the Arabian Gulf States*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal site-quality criterion proving under annual partition `nClear + nCloud = N`, clear photometric nights strictly outnumber cloudy nights (`nCloud < nClear`) IFF cloud cover occupies strictly less than half the year (`2 * nCloud < N`):
2. Zero-axiom `[]` `365`-night `(295, 70)` observatory-site kernel.
-/

theorem gulf_obs_clear_majority_iff (nClear nCloud N : Nat) (h : nClear + nCloud = N) :
    nCloud < nClear ↔ 2 * nCloud < N := by
  exact ⟨fun hlt => by omega, fun h2 => by omega⟩

theorem gulf_obs_kernel : 295 + 70 = 365 ∧ 2 * 70 < 365 := by
  exact ⟨rfl, by decide⟩

#print axioms gulf_obs_clear_majority_iff
#print axioms gulf_obs_kernel
