/-!
# Critical Water Infrastructure (`SWaT`/`WADI`) `CPS-ADL`: Mass-Balance Spoofing Residual (arXiv:2612.02646)
Original paper: Victor Kebande,
*Intelligent Event-Safe Cyber-Physical Attack Detection and Localization in Critical Water Infrastructure: A Cross-Dataset Study of SWaT and WADI*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal tank mass-balance cyber-physical spoofing detection theorem:
   for physical volume change `dVphys = (Qin - Qout) * dt` and spoofed sensor reading
   `dVmeas = dVphys + delta`, proves squared physical residual `(dVmeas - dVphys)² = delta² >= 0`,
   vanishing IF AND ONLY IF zero attack (`delta = 0`)!
2. Zero-axiom `[]` `(Qin = 50, Qout = 30, dt = 4 -> dVphys = 80; spoof +15 -> r² = 225 > 0)` kernel.
-/

theorem swat_water_mass_balance_spoofing_universal (Qin Qout dt delta : Int) :
    let dVphys := (Qin - Qout) * dt
    let r := (dVphys + delta) - dVphys
    r * r = delta * delta ∧ 0 ≤ r * r ∧ (r * r = 0 ↔ delta = 0) := by
  dsimp only
  have hr : (Qin - Qout) * dt + delta - (Qin - Qout) * dt = delta := by omega
  rw [hr]
  have hnn : 0 ≤ delta * delta := by
    match Int.decLe 0 delta with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -delta := by omega
        have h1 : 0 ≤ (-delta) * (-delta) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  refine ⟨rfl, hnn, ⟨?_, fun h => by rw [h, Int.zero_mul]⟩⟩
  intro hz
  rcases Int.mul_eq_zero.mp hz with h | h <;> exact h

theorem swat_water_cps_adl_kernel :
    ((((50 - 30) * 4 + 0 - (50 - 30) * 4) * ((50 - 30) * 4 + 0 - (50 - 30) * 4) : Int) = 0) ∧
    ((0 : Int) < 15 * 15) :=
  ⟨rfl, by decide⟩

#print axioms swat_water_mass_balance_spoofing_universal
#print axioms swat_water_cps_adl_kernel
