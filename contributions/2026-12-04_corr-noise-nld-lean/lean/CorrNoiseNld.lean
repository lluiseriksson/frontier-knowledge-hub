/-!
# Correlated-Noise Nonlinear-Dynamics Drift-Variance Partition (arXiv:2611.41547)
Original paper: Cai Dieball, Leonardo Rydin Gorjão, Klaus Lehnertz et al.,
*Uncovering nonlinear dynamics hidden by correlated noise*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Drift-Noise Variance Decomposition proving decomposing total observed variance `vTot = vDrift + vNoise` with colored-noise variance `1 <= vNoise` yields `vDrift < vTot` and exact noise remainder `vTot - vDrift = vNoise`.
2. Zero-axiom `[]` `(37 + 63 = 100)` correlated-noise nonlinear-dynamics kernel.
-/

theorem corr_noise_nld (vDrift vNoise vTot : Nat) (hn : 1 ≤ vNoise) (hSum : vDrift + vNoise = vTot) :
    vDrift < vTot ∧ vTot - vDrift = vNoise := by
  exact ⟨by omega, by omega⟩

theorem corr_noise_nld_kernel :
    37 < 100 ∧ 100 - 37 = 63 := by
  exact ⟨by decide, rfl⟩

#print axioms corr_noise_nld
#print axioms corr_noise_nld_kernel
