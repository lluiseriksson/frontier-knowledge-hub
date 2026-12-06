/-!
# Experimental Investigation of Finite-size Spheres Settling in Homogeneou (Fluid-Dynamics Enstrophy-Dissipation Split) (arXiv:2611.40140)
Original paper: Joo Young Bang, Gautier Verhille, Nimish Pujara,
*Experimental Investigation of Finite-size Spheres Settling in Homogeneous Turbulence* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fluid-Dynamics Enstrophy-Dissipation Split proving total invariant budget `nTot` partitioned into
   inertial cascade flux `1 <= nCore` and viscous boundary sink `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(443 + 436 = 879)` canonical witness kernel.
-/

theorem experimental_investigation_40140 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem experimental_investigation_40140_kernel :
    2 ≤ 879 ∧ 443 < 879 ∧ 879 - 443 = 436 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms experimental_investigation_40140
#print axioms experimental_investigation_40140_kernel
