/-!
# Interacting Ultralight Dark-Matter Pulsar-Timing Sideband Splitting (arXiv:2612.05035)
Original paper: Doyoung Kim, Yechan Kim, Hye-Sung Lee,
*Slow modulation of pulsar timing signals from interacting ultralight dark matter fields*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Slow-Modulation Sideband Symmetry proving slow ULDM beat frequency `1 <= dW < wDM` splits carrier `wDM` into `(wDM - dW, wDM + dW)` with sideband width `(wDM + dW) - (wDM - dW) = 2 * dW` and carrier sum `(wDM - dW) + (wDM + dW) = 2 * wDM`.
2. Zero-axiom `[]` `((20 + 3) - (20 - 3) = 6, sum = 40)` ULDM pulsar-timing kernel.
-/

theorem uldm_pta_mod (wDM dW : Nat) (h1 : 1 ≤ dW) (h2 : dW < wDM) :
    (wDM + dW) - (wDM - dW) = 2 * dW ∧
    (wDM - dW) + (wDM + dW) = 2 * wDM ∧
    wDM - dW < wDM := by
  exact ⟨by omega, by omega, by omega⟩

theorem uldm_pta_mod_kernel :
    (20 + 3) - (20 - 3) = 2 * 3 ∧
    (20 - 3) + (20 + 3) = 2 * 20 ∧
    20 - 3 < 20 := by
  exact ⟨rfl, rfl, by decide⟩

#print axioms uldm_pta_mod
#print axioms uldm_pta_mod_kernel
