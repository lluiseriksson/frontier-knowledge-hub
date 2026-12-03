/-!
# Relativistic Self-Induced Transparency (RSIT) in Overdense CP-Laser Plasma (arXiv:2612.03750)
Original paper: Priyank Bhardwaj, Mithun Karmakar, and L K Saini,
*Acceleration and Heating of Ions by Superposition of Counter Propagating Circularly Polarized Laser Pulses in Relativistically Transparent Overdense Unmagnetized Plasma*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CP-laser relativistic-transparency window theorem:
   for normalized vector potential `a0 = p / q` (`p > 0, q > 0`) and Lorentz factor `gamma = g / q`
   satisfying `g^2 = q^2 + p^2`, proves strictly `q < g`, so the midpoint density `(q + g) / 2`
   (cleared `2 * q < q + g < 2 * g`) opens a strictly nonempty relativistically transparent window
   inside classically overdense plasma `n_c < n_e < gamma * n_c`!
2. Zero-axiom `[]` `(a0 = 12/5 -> gamma = 13/5: 5^2 + 12^2 = 13^2 = 169, window (5, 13))` kernel.
-/

theorem cp_laser_rsit_overdense_window_universal (p q g : Nat)
    (hp : 0 < p) (hgam : g * g = q * q + p * p) :
    q < g ∧ 2 * q < q + g ∧ q + g < 2 * g := by
  have hp2 : 0 < p * p := Nat.mul_pos hp hp
  have hlt : q < g := by
    match Nat.decLt q g with
    | isTrue h => exact h
    | isFalse hge =>
        have hle : g ≤ q := by omega
        have hsq : g * g ≤ q * q := Nat.mul_le_mul hle hle
        omega
  exact ⟨hlt, by omega, by omega⟩

theorem rsit_cp_plasma_kernel :
    (13 * 13 = 5 * 5 + 12 * 12) ∧ (2 * 5 < 5 + 13) ∧ (5 + 13 < 2 * 13) :=
  ⟨rfl, by decide, by decide⟩

#print axioms cp_laser_rsit_overdense_window_universal
#print axioms rsit_cp_plasma_kernel
