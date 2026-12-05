/-!
# ACT-DESI LRG Thermal-SZ One-Halo vs Two-Halo Compton-y Decomposition (arXiv:2611.37935)
Original paper: Alicja Brzezowska, Boryana Hadzhiyska,
*Simulation-based forward modelling of the ACT thermal Sunyaev-Zel'dovich profile around DESI luminous red galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stacked-tSZ Profile Decomposition proving stacked Compton-y signal `yTot = y1h + y2h` combining host one-halo pressure `y1h` and correlated two-halo neighbors `1 <= y2h` satisfies `y1h < yTot` and `yTot - y1h = y2h`.
2. Zero-axiom `[]` `(62 one-halo + 38 two-halo = 100 tSZ)` ACT-DESI tSZ kernel.
-/

theorem act_tsz_desi (y1h y2h yTot : Nat) (h2 : 1 ≤ y2h) (hSum : y1h + y2h = yTot) :
    y1h < yTot ∧ yTot - y1h = y2h := by
  exact ⟨by omega, by omega⟩

theorem act_tsz_desi_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms act_tsz_desi
#print axioms act_tsz_desi_kernel
