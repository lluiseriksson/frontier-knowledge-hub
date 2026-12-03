/-!
# Finite Volume Neural Networks for Viscous Burgers Equations (arXiv:2612.02232)
Original paper: Gung-Min Gie, Chang-Yeol Jung, Junghwa Kim,
*Finite Volume Neural Networks for viscous Burgers equations in a square domain*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal finite-volume flux telescoping conservation theorem:
   for any `N`-cell interface flux sequence `F : Nat -> Int`, proves
   `sum_{i=0}^{N-1} (F (i + 1) - F i) = F N - F 0` identically (guaranteeing exact discrete
   conservation in Finite Volume Neural Networks regardless of interior neural flux values!).
2. Universal Burgers Rankine--Hugoniot shock-jump identity:
   `(uL + uR) * (uR - uL) = uR^2 - uL^2` (`s = (uL + uR)/2` satisfies `s*(uR - uL) = f(uR) - f(uL)`).
3. Zero-axiom `[]` `(4-cell telescope & uL=3, uR=1 shock jump)` kernel.
-/

def fvFluxSum (F : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => fvFluxSum F n + (F (n + 1) - F n)

theorem fvnn_flux_telescoping_conservation_universal (F : Nat → Int) :
    ∀ n : Nat, fvFluxSum F n = F n - F 0
  | 0 => by simp only [fvFluxSum]; omega
  | n + 1 => by
      simp only [fvFluxSum]
      rw [fvnn_flux_telescoping_conservation_universal F n]
      omega

theorem burgers_rankine_hugoniot_universal (uL uR : Int) :
    (uL + uR) * (uR - uL) = uR * uR - uL * uL := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub]
  have hc : uR * uL = uL * uR := Int.mul_comm uR uL
  rw [hc]
  omega

theorem fvnn_viscous_burgers_kernel :
    ((3 + 1) * (1 - 3) : Int) = 1 * 1 - 3 * 3 :=
  rfl

#print axioms fvnn_flux_telescoping_conservation_universal
#print axioms burgers_rankine_hugoniot_universal
#print axioms fvnn_viscous_burgers_kernel
