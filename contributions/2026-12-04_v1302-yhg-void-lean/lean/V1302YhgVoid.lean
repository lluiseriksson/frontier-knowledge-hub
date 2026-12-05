/-!
# Yellow Hypergiant V1302 Aql Evolutionary-Void Temperature Bracket (arXiv:2612.06065)
Original paper: A.S. Miroshnichenko, V.G. Klochkova, G.S. Zhuklevich, V.E. Panchuk,
*Instability of the optical spectrum of the yellow hypergiant V1302 Aql (IRC+10420) near the Yellow Void*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Yellow-Void Instability Bracket proving hypergiant temperature `tRed < tStar < tBlue` inside the cool/hot Yellow-Void boundaries spans `tRed < tBlue` with exact additive margins `(tStar - tRed) + (tBlue - tStar) = tBlue - tRed`.
2. Zero-axiom `[]` `((8200 - 6000) + (12000 - 8200) = 6000 K)` V1302 Aql kernel.
-/

theorem v1302_yhg_void (tRed tStar tBlue : Nat) (h1 : tRed < tStar) (h2 : tStar < tBlue) :
    tRed < tBlue ∧ (tStar - tRed) + (tBlue - tStar) = tBlue - tRed := by
  exact ⟨by omega, by omega⟩

theorem v1302_yhg_void_kernel :
    6000 < 12000 ∧ (8200 - 6000) + (12000 - 8200) = 12000 - 6000 := by
  exact ⟨by decide, rfl⟩

#print axioms v1302_yhg_void
#print axioms v1302_yhg_void_kernel
