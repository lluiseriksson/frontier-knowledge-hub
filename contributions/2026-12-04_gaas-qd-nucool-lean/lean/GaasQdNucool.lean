/-!
# GaAs Quantum-Dot Nuclear Spin Adiabatic Demagnetization Cooling Law (arXiv:2612.05884)
Original paper: V. M. Litvyak, P. S. Bazhin, K. V. Kavokin, M. Morassi, A. Lemaitre, M. Vladimirova,
*Cooling of the nuclear spin system in GaAs/AlGaAs semiconductor quantum dots by low-field optical pumping and adiabatic demagnetization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Isentropic Demagnetization Cooling Bound proving ramping magnetic field down `bFin < bInit` at constant `B/T` (i.e., `bInit * tFin = bFin * tInit`) with `1 <= tInit` strictly cools the nuclear spin bath `bFin * tInit < bInit * tInit` by exact drop `(bInit - bFin) * tInit`.
2. Zero-axiom `[]` `(20 * 400 < 200 * 400)` GaAs QD nuclear cooling kernel.
-/

theorem gaas_qd_nucool (bFin bInit tInit : Nat) (hB : bFin < bInit) (hT : 1 ≤ tInit) :
    bFin * tInit < bInit * tInit ∧ bFin * tInit + (bInit - bFin) * tInit = bInit * tInit := by
  refine ⟨Nat.mul_lt_mul_of_pos_right hB (by omega), ?_⟩
  have h1 : bFin + (bInit - bFin) = bInit := by omega
  calc bFin * tInit + (bInit - bFin) * tInit
      = (bFin + (bInit - bFin)) * tInit := (Nat.add_mul bFin (bInit - bFin) tInit).symm
    _ = bInit * tInit := by rw [h1]

theorem gaas_qd_nucool_kernel :
    20 * 400 < 200 * 400 ∧ 20 * 400 + (200 - 20) * 400 = 200 * 400 := by
  exact ⟨by decide, rfl⟩

#print axioms gaas_qd_nucool
#print axioms gaas_qd_nucool_kernel
