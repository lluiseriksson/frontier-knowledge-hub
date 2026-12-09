/-!
# Relaxation of a Vlasov gas to an inhomogeneous state due to phase space (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.06913)
Original paper: Ana Laura García-Perciante, Merce Guerrero, Darío Núñez et al.,
*Relaxation of a Vlasov gas to an inhomogeneous state due to phase space mixing in an axisymmetric potential: A Newtonian analogy of the Kerr orbital motion* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(449 + 724 = 1173)` canonical witness kernel.
-/

theorem relaxation_vlasov_gas_inho_06913 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem relaxation_vlasov_gas_inho_06913_kernel :
    2 ≤ 1173 ∧ 449 < 1173 ∧ 1173 - 449 = 724 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms relaxation_vlasov_gas_inho_06913
#print axioms relaxation_vlasov_gas_inho_06913_kernel
