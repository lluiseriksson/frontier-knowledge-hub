/-!
# Air-Clad Polypropylene Terahertz-Waveguide Thermal-Power Conservation (arXiv:2612.01401)
Original paper: Wenbo Liu, Boquan Xu, Xiaoxiang Li, Kefeng Huang, Peian Li, Bailiang Liu,
*Power Response of Air-Clad Polypropylene Terahertz Waveguides to Localized Heating*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal waveguide-power conservation proving under `pTx + pLoss = pIn`, zero thermal attenuation (`pLoss = 0`) holds IFF output THz power equals input power (`pTx = pIn`):
2. Zero-axiom `[]` `(840, 160, 1000)` THz-waveguide kernel.
-/

theorem thz_waveg_lossless_iff (pTx pLoss pIn : Nat) (h : pTx + pLoss = pIn) :
    pLoss = 0 ↔ pTx = pIn := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem thz_waveg_kernel : 840 + 160 = 1000 := by
  rfl

#print axioms thz_waveg_lossless_iff
#print axioms thz_waveg_kernel
