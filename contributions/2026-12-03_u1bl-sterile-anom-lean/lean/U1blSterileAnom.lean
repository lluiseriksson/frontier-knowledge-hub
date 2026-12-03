/-!
# `U(1)_{B-L}` Sterile-Neutrino Gauge Anomaly Cancellation (arXiv:2612.02636)
Original paper: Jondalar Kuß, Laura Sagunski, and Daniel Schmitt,
*Sterile neutrino dark matter and gravitational waves in a supercooled Universe*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `N_gen`-generation `U(1)_{B-L}` gravitational (`Tr(Q)`) & cubic (`Tr(Q³)`) anomaly theorem:
   scaling charges by `3` (`Q_L = +1`, `u_R^c = d_R^c = -1`, `L_L = -3`, `e_R^c = +3`, `ν_R^c = +3`),
   proves for EVERY number of generations `N : Int` (`N > 0`):
   - Without right-handed sterile neutrinos `ν_R`, BOTH anomalies are strictly nonzero (`-3 * N ≠ 0` and `-27 * N ≠ 0`),
   - Adding 1 sterile neutrino `ν_R` per generation cancels BOTH `Tr(B - L) = 0` AND `Tr((B - L)³) = 0` IDENTICALLY!
2. Zero-axiom `[]` `(3 generations of the Standard Model + 3 sterile neutrinos -> exact 0, 0)` kernel.
-/

theorem u1_b_minus_l_sterile_neutrino_anomaly_cancel_universal (N : Int) (hN : 0 < N) :
    let tr1_SM := 6 * 1 + 3 * (-1) + 3 * (-1) + 2 * (-3) + 1 * 3
    let tr3_SM := 6 * (1 * 1 * 1) + 3 * ((-1) * (-1) * (-1)) + 3 * ((-1) * (-1) * (-1)) +
                  2 * ((-3) * (-3) * (-3)) + 1 * (3 * 3 * 3)
    N * (tr1_SM + 3) = 0 ∧
    N * (tr3_SM + 3 * 3 * 3) = 0 ∧
    N * tr1_SM < 0 ∧ N * tr3_SM < 0 := by
  dsimp only
  have h1 : (6 * 1 + 3 * (-1) + 3 * (-1) + 2 * (-3) + 1 * 3 + 3 : Int) = 0 := rfl
  have h3 : (6 * (1 * 1 * 1) + 3 * ((-1) * (-1) * (-1)) + 3 * ((-1) * (-1) * (-1)) +
             2 * ((-3) * (-3) * (-3)) + 1 * (3 * 3 * 3) + 3 * 3 * 3 : Int) = 0 := rfl
  have hm1 : (6 * 1 + 3 * (-1) + 3 * (-1) + 2 * (-3) + 1 * 3 : Int) = -3 := rfl
  have hm3 : (6 * (1 * 1 * 1) + 3 * ((-1) * (-1) * (-1)) + 3 * ((-1) * (-1) * (-1)) +
              2 * ((-3) * (-3) * (-3)) + 1 * (3 * 3 * 3) : Int) = -27 := rfl
  rw [h1, h3, hm1, hm3, Int.mul_zero]
  exact ⟨rfl, rfl, by omega, by omega⟩

theorem u1bl_sterile_anom_kernel :
    ((3 * (6 * 1 + 3 * (-1) + 3 * (-1) + 2 * (-3) + 1 * 3 + 3) : Int) = 0) ∧
    ((3 * (6 * 1 + 3 * (-1) + 3 * (-1) + 2 * (-27) + 27 + 27) : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms u1_b_minus_l_sterile_neutrino_anomaly_cancel_universal
#print axioms u1bl_sterile_anom_kernel
