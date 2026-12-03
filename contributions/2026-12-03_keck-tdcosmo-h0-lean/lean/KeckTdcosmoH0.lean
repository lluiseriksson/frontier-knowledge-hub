/-!
# Keck AO Strongly Lensed Quasars: Time-Delay Cosmography `H₀ · Δt` Reciprocity (arXiv:2612.02706)
Original paper: Hadrien Paugnat, Michael N. Martinez, Tommaso Treu, Anna M. Nierenberg, Jessica R. Lu, et al.,
*Strongly lensed quasar science with the Keck All-sky Precision Adaptive-optics system*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal time-delay cosmography reciprocity theorem (`H1 * dt1 = H2 * dt2`):
   for positive Hubble constants `H1, H2 > 0` and positive lensed-image time delays `dt1, dt2 > 0`
   at fixed lens-potential factor `H1 * dt1 = H2 * dt2`, proves `dt1 < dt2 ↔ H2 < H1`!
2. Zero-axiom `[]` `(H1 = 70, dt1 = 100 vs H2 = 60, dt2 = 100? -> H1 = 75, dt1 = 80 vs H2 = 60, dt2 = 100: 75*80 = 60*100)` kernel.
-/

theorem tdcosmo_h0_time_delay_reciprocity_universal (H1 H2 dt1 dt2 : Nat)
    (hH1 : 0 < H1) (_hH2 : 0 < H2) (_hd1 : 0 < dt1) (_hd2 : 0 < dt2)
    (hlens : H1 * dt1 = H2 * dt2) :
    dt1 < dt2 ↔ H2 < H1 := by
  constructor
  · intro hdt
    match Nat.decLt H2 H1 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : H1 * dt1 < H1 * dt2 := Nat.mul_lt_mul_of_pos_left hdt hH1
        have h2 : H1 * dt2 ≤ H2 * dt2 := Nat.mul_le_mul_right dt2 (by omega)
        omega
  · intro hH
    match Nat.decLt dt1 dt2 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : H2 * dt2 ≤ H2 * dt1 := Nat.mul_le_mul_left H2 (by omega)
        have h2 : H2 * dt1 < H1 * dt1 := Nat.mul_lt_mul_of_pos_right hH (by omega)
        omega

theorem keck_tdcosmo_h0_kernel :
    (75 * 80 = 60 * 100) ∧ (80 < 100) ∧ (60 < 75) :=
  ⟨rfl, by decide, by decide⟩

#print axioms tdcosmo_h0_time_delay_reciprocity_universal
#print axioms keck_tdcosmo_h0_kernel
