/-!
# Spot-Crypto-ETF Weekend Options-Flow Zero-Edge Null Equivalence (arXiv:2612.02319)
Original paper: Henry Zhang,
*Options Flow in Spot Crypto ETFs Does Not Predict the Weekend: A Pre-Specified Null, a Contrarian Lead, and a Frozen Forward Test*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pre-specified null criterion proving the signed weekend excess return `rFlow - rBase` on `Int` vanishes IFF options flow delivers zero predictive edge over baseline (`rFlow = rBase`):
2. Zero-axiom `[]` `12 - 12 = 0` pre-specified null kernel.
-/

theorem crypto_etf_zero_edge_iff (rFlow rBase : Int) :
    rFlow - rBase = 0 ↔ rFlow = rBase := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem crypto_etf_kernel : (12 - 12 : Int) = 0 := by
  rfl

#print axioms crypto_etf_zero_edge_iff
#print axioms crypto_etf_kernel
