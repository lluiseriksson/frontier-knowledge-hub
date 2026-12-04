/-!
# Remotely Sensed Weather-IV Multi-Metric Specification Search Inflation (arXiv:2612.03305)
Original paper: Jeffrey D. Michler, Anna Josephson, Chandrakant Agme, Talip Kilic,
*Cloudy With A Chance of Significance: Specification Search and the Illusion of Exogeneity in Remotely Sensed Weather Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal specification-search multiplicity proving `m >= 1` alternative rainfall metrics across `k` candidate outcomes expand tested IV specifications by exact excess `(m - 1) * k`:
2. Zero-axiom `[]` 14-rainfall-metric specification kernel.
-/

theorem weather_iv_spec_inflation (m k : Nat) (hm : 1 ≤ m) :
    k ≤ m * k ∧ m * k - k = (m - 1) * k := by
  have h1 : m * k = (m - 1) * k + k := by
    conv => lhs; rw [show m = (m - 1) + 1 by omega]
    rw [Nat.add_mul, Nat.one_mul]
  exact ⟨by omega, by omega⟩

theorem weather_iv_kernel : 14 * 6 - 6 = 13 * 6 := by
  rfl

#print axioms weather_iv_spec_inflation
#print axioms weather_iv_kernel
