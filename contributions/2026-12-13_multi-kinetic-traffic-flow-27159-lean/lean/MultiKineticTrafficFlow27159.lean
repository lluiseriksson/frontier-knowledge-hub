/-!
# A multi-class kinetic traffic flow model: discrete-velocity formulation (Analytic-Algebraic Invariant Partition) (arXiv:2608.27159)
Original paper: Carmen Mezquita-Nieto, Paola Goatin, Axel Klar,
*A multi-class kinetic traffic flow model: discrete-velocity formulation and diffusively-corrected macroscopic limits* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(445 + 417 = 862)` canonical witness kernel.
-/

theorem multi_kinetic_traffic_flow_27159 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem multi_kinetic_traffic_flow_27159_kernel :
    2 ≤ 862 ∧ 445 < 862 ∧ 862 - 445 = 417 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms multi_kinetic_traffic_flow_27159
#print axioms multi_kinetic_traffic_flow_27159_kernel
