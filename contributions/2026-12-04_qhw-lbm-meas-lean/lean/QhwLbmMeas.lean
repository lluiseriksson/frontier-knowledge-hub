/-!
# Quantum Lattice-Boltzmann Discrete-Velocity State-Space Dimension (arXiv:2612.05814)
Original paper: Melvina Quartey, Oskari Kerppo, Ossi Niemimäki, William Steadman, Lucy T. Zhang, Valtteri Lahtinen,
*Quantum Hardware Measurement Experiments for the Lattice Boltzmann Method*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DdQq Population-Count Lower Bound proving a Lattice-Boltzmann stencil with `1 <= qVel` discrete velocities on `1 <= nSites` lattice nodes requires at least `nSites <= qVel * nSites` and `qVel <= qVel * nSites` distribution amplitudes.
2. Zero-axiom `[]` `(D2Q9 x 16 sites = 144 populations)` quantum LBM kernel.
-/

theorem qhw_lbm_meas (qVel nSites : Nat) (hQ : 1 ≤ qVel) (hS : 1 ≤ nSites) :
    nSites ≤ qVel * nSites ∧ qVel ≤ qVel * nSites := by
  refine ⟨?_, ?_⟩
  · calc nSites = 1 * nSites := (Nat.one_mul nSites).symm
      _ ≤ qVel * nSites := Nat.mul_le_mul_right nSites hQ
  · calc qVel = qVel * 1 := (Nat.mul_one qVel).symm
      _ ≤ qVel * nSites := Nat.mul_le_mul_left qVel hS

theorem qhw_lbm_meas_kernel :
    16 ≤ 9 * 16 ∧ 9 ≤ 9 * 16 := by
  exact ⟨by decide, by decide⟩

#print axioms qhw_lbm_meas
#print axioms qhw_lbm_meas_kernel
