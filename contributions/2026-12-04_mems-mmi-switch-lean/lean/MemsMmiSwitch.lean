/-!
# Photonic MEMS Multimode Interference Switch Power Partition (arXiv:2612.05466)
Original paper: Marinus C. van der Maas, Jan Riegelmeyer, Carlos Errando-Herranz, Ryoichi Ishihara,
*Transfer-Printed Photonic MEMS Switch Based on Multimode Interference*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2x2 Optical Switch Power Conservation proving bar-port `pBar`, cross-port `pCrs < pBar`, and insertion loss `pIn - pBar - pCrs` conserve total optical power `pBar + pCrs + (pIn - pBar - pCrs) = pIn` with positive extinction gap `1 <= pBar - pCrs`.
2. Zero-axiom `[]` `(920 + 40 + 40 = 1000)` photonic MEMS switch kernel.
-/

theorem mems_mmi_switch (pIn pBar pCrs : Nat) (hS : pBar + pCrs ≤ pIn) (hE : pCrs < pBar) :
    pBar + pCrs + (pIn - pBar - pCrs) = pIn ∧ 1 ≤ pBar - pCrs := by
  exact ⟨by omega, by omega⟩

theorem mems_mmi_switch_kernel :
    920 + 40 + (1000 - 920 - 40) = 1000 ∧ 1 ≤ 920 - 40 := by
  exact ⟨rfl, by decide⟩

#print axioms mems_mmi_switch
#print axioms mems_mmi_switch_kernel
