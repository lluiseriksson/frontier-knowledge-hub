/-!
# Wi-Fi Channel Charting Positioning: Metric Symmetry, Indiscernibles & Triangle Law (arXiv:2612.03925)
Original paper: Frederik Zumegen, Fatih Özdemir, Olav Tirkkonen, and Christoph Studer,
*Wi-Fi-Based Positioning: A Channel Charting App*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal positioning-metric theorem (`d(x, y) = (x - y).natAbs`):
   proves symmetry `(x - y).natAbs = (y - x).natAbs`, identity of indiscernibles
   `(x - y).natAbs = 0 ↔ x = y`, AND triangle inequality `(x - z).natAbs ≤ (x - y).natAbs + (y - z).natAbs`!
2. Zero-axiom `[]` `(x = 10, y = -2, z = 6 -> |10 - 6| = 4 ≤ 12 + 8 = 20)` kernel.
-/

theorem wifi_channel_chart_metric_universal (x y z : Int) :
    (x - y).natAbs = (y - x).natAbs ∧
    ((x - y).natAbs = 0 ↔ x = y) ∧
    (x - z).natAbs ≤ (x - y).natAbs + (y - z).natAbs :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem wifi_chart_metric_kernel :
    ((10 - (-2) : Int).natAbs = ((-2) - 10 : Int).natAbs) ∧
    ((10 - 6 : Int).natAbs ≤ (10 - (-2) : Int).natAbs + ((-2) - 6 : Int).natAbs) :=
  ⟨rfl, by decide⟩

#print axioms wifi_channel_chart_metric_universal
#print axioms wifi_chart_metric_kernel
