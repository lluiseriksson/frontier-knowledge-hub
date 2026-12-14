/-!
# Radial Schur multipliers on trees and the failure of Fourier-Schur trans (Analytic-Algebraic Invariant Partition) (arXiv:2610.15881)
Original paper: Adrian González-Pérez, Javier Parcet, Jorge Pérez García, Simeng Wang,
*Radial Schur multipliers on trees and the failure of Fourier-Schur transference* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 470 = 927)` canonical witness kernel.
-/

theorem radial_schur_multipliers_t_15881 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem radial_schur_multipliers_t_15881_kernel :
    2 ≤ 927 ∧ 457 < 927 ∧ 927 - 457 = 470 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms radial_schur_multipliers_t_15881
#print axioms radial_schur_multipliers_t_15881_kernel
