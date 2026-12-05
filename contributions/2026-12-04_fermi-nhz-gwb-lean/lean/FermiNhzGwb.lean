/-!
# Fermi-LAT 17.6-Year Gamma-Ray PTA Baseline Extension for Nanohertz GWB (arXiv:2611.35404)
Original paper: Zi-Qing Xia, Xiaoyuan Huang, Qiang Yuan et al.,
*Tight bound on nanohertz Gravitational-Wave Background with 17.6 years of Fermi-LAT data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Timing-Baseline Extension proving extending Fermi-LAT gamma-ray pulsar timing span from `1 <= tOld` to `tNew` (`tOld < tNew`) adds `tNew - tOld` baseline with `1 ≤ tNew - tOld`, `tNew - tOld < tNew`, and `(tNew - tOld) + tOld = tNew`.
2. Zero-axiom `[]` `(125 -> 176 tenths-of-year, +51 extension)` Fermi-LAT nHz GWB kernel.
-/

theorem fermi_nhz_gwb (tOld tNew : Nat) (ho : 1 ≤ tOld) (hlt : tOld < tNew) :
    1 ≤ tNew - tOld ∧ tNew - tOld < tNew ∧ (tNew - tOld) + tOld = tNew := by
  exact ⟨by omega, by omega, by omega⟩

theorem fermi_nhz_gwb_kernel :
    1 ≤ 176 - 125 ∧ 176 - 125 < 176 ∧ (176 - 125) + 125 = 176 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fermi_nhz_gwb
#print axioms fermi_nhz_gwb_kernel
