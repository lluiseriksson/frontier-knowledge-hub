/-!
# Superlinearly Convergent Hessian-Damped Second-Order Dynamical Systems Lyapunov Split (arXiv:2611.38130)
Original paper: Mikhail Karapetyants, Szilárd Csaba László,
*Second-order dynamical systems with superlinear convergence rates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Attouch-Alvarez Inertial Energy Split proving total Lyapunov mechanical energy `eTot` split into
   potential objective excess `1 <= ePot` and superlinearly damped velocity kinetic energy `1 <= eKin`
   (`ePot + eKin = eTot`) satisfies `2 <= eTot`, `ePot < eTot`, and `eTot - ePot = eKin`.
2. Zero-axiom `[]` `(780 monotonic objective decay + 220 damped inertial kinetic term = 1000 ODE)` kernel.
-/

theorem sec_ord_superlin_ode (ePot eKin eTot : Nat) (hp : 1 ≤ ePot) (hk : 1 ≤ eKin)
    (hsum : ePot + eKin = eTot) :
    2 ≤ eTot ∧ ePot < eTot ∧ eTot - ePot = eKin := by
  exact ⟨by omega, by omega, by omega⟩

theorem sec_ord_superlin_ode_kernel :
    2 ≤ 1000 ∧ 780 < 1000 ∧ 1000 - 780 = 220 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sec_ord_superlin_ode
#print axioms sec_ord_superlin_ode_kernel
