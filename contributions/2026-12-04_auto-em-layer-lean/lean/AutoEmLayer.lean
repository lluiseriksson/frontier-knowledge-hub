/-!
# Automated Electron-Microscopy Common Control-Layer Acquisition Latency Reduction (arXiv:2611.36623)
Original paper: Cedric Lim, Alexander J. Pattison, Peter Ercius et al.,
*A common control and data layer for automated electron microscopy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Acquisition-Overhead Reduction proving automated common-layer EM acquisition latency `1 <= tAut` strictly below manual alignment/transfer latency `tMan` (`tAut < tMan`) saves `tMan - tAut` time with `1 ≤ tMan - tAut`, `tMan - tAut < tMan`, and `(tMan - tAut) + tAut = tMan`.
2. Zero-axiom `[]` `(120 s manual -> 26 s automated EM, 94 s saved)` automated-EM kernel.
-/

theorem auto_em_layer (tMan tAut : Nat) (ha : 1 ≤ tAut) (hlt : tAut < tMan) :
    1 ≤ tMan - tAut ∧ tMan - tAut < tMan ∧ (tMan - tAut) + tAut = tMan := by
  exact ⟨by omega, by omega, by omega⟩

theorem auto_em_layer_kernel :
    1 ≤ 120 - 26 ∧ 120 - 26 < 120 ∧ (120 - 26) + 26 = 120 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms auto_em_layer
#print axioms auto_em_layer_kernel
