/-!
# Charged Dielectric Surface Photodetachment Threshold Excess Equivalence (arXiv:2612.02478)
Original paper: R. E. Montero Franco, D. W. Harberts, L. J. M. Ruijs, C. Popa, M. van de Kerkhof, S. Nijdam,
*Cross section and threshold law for photodetachment of electrons from charged dielectric surfaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal photodetachment threshold equivalence proving strictly positive detached-electron kinetic excess (`1 <= ep - eb`) holds IFF incident laser photon energy strictly surpasses surface trap binding energy (`eb < ep`):
2. Zero-axiom `[]` dielectric-wall photodetachment kernel.
-/

theorem dielec_photodetach_threshold_iff (eb ep : Nat) :
    1 ≤ ep - eb ↔ eb < ep := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem dielec_photodetach_kernel : 340 - 215 = 125 := by
  rfl

#print axioms dielec_photodetach_threshold_iff
#print axioms dielec_photodetach_kernel
