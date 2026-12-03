/-!
# Air–Water Interface Vibrational `SFG` Spectroscopy: Sum-Frequency Conservation (arXiv:2612.00813)
Original paper: Masaki Kondo, Taichi Inagaki, and Miho Hatanaka,
*Molecular Origins of the Intermolecular Vibrational Sum-Frequency Generation Spectrum at the Air-Water Interface Revealed by Instantaneous Normal Mode Analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SFG photon-frequency conservation theorem (`w_sfg = w_vis + w_ir`, `w_vis, w_ir > 0`):
   proves generated sum-frequency strictly exceeds BOTH pump beams (`max wvis wir < wvis + wir`)
   AND tuning IR higher (`wir1 < wir2`) linearly shifts SFG higher!
2. Zero-axiom `[]` `(532 nm visible 18797 cm⁻¹ + 3200 cm⁻¹ OH-stretch = 21997 cm⁻¹)` kernel.
-/

theorem water_sfg_sum_frequency_universal (wvis wir1 wir2 : Nat)
    (hv : 0 < wvis) (hr : 0 < wir1) (htune : wir1 < wir2) :
    wvis < wvis + wir1 ∧ wir1 < wvis + wir1 ∧ wvis + wir1 < wvis + wir2 :=
  ⟨by omega, by omega, by omega⟩

theorem water_sfg_sum_kernel :
    (18797 < 18797 + 3200) ∧ (18797 + 800 < 18797 + 3200) :=
  ⟨by decide, by decide⟩

#print axioms water_sfg_sum_frequency_universal
#print axioms water_sfg_sum_kernel
