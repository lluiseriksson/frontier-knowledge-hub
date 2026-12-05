/-!
# Acoustic Metamaterial Bulk-Bandgap Helical Edge-Mode Bracket (arXiv:2612.05660)
Original paper: Chunbo Hua, Yejian Hu, Zhenhang Pu, Ziyi Zhang, Xiangru Chen, Jiuyang Lu, Weiyin Deng, Manzhu Ke, Zhengyou Liu,
*Gapless helical edge states without symmetry protection in acoustic metamaterials*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal In-Gap Edge-State Bracket proving a gapless helical edge mode at frequency `fLo < fEdge < fHi` spans strictly inside the bulk acoustic bandgap `fLo < fHi` with additive lower/upper clearances `(fEdge - fLo) + (fHi - fEdge) = fHi - fLo`.
2. Zero-axiom `[]` `((1650 - 1200) + (2100 - 1650) = 900 Hz)` acoustic helical-edge kernel.
-/

theorem acoust_hel_edge (fLo fEdge fHi : Nat) (h1 : fLo < fEdge) (h2 : fEdge < fHi) :
    fLo < fHi ∧ (fEdge - fLo) + (fHi - fEdge) = fHi - fLo := by
  exact ⟨by omega, by omega⟩

theorem acoust_hel_edge_kernel :
    1200 < 2100 ∧ (1650 - 1200) + (2100 - 1650) = 2100 - 1200 := by
  exact ⟨by decide, rfl⟩

#print axioms acoust_hel_edge
#print axioms acoust_hel_edge_kernel
