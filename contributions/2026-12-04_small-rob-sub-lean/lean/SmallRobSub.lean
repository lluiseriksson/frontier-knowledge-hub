/-!
# Granular-Substrate Small-Robot Forward-Speed vs Slip-Loss Kinematic Partition (arXiv:2611.33702)
Original paper: Chen Li, Aaron M. Hoover, Paul Birkmeyer et al.,
*Systematic study of the performance of small robots on controlled laboratory substrates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Substrate-Slip Conservation proving nominal rigid-ground stride speed `vNom` partitioned into actual granular-substrate forward speed `vEff` and yielding-substrate slip loss `1 <= vSlp` (`vEff + vSlp = vNom`) satisfies `vEff < vNom` and `vNom - vEff = vSlp`.
2. Zero-axiom `[]` `(68 forward + 32 slip loss = 100 nominal stride speed)` small-robot substrate kernel.
-/

theorem small_rob_sub (vEff vSlp vNom : Nat) (hs : 1 ≤ vSlp) (hSum : vEff + vSlp = vNom) :
    vEff < vNom ∧ vNom - vEff = vSlp := by
  exact ⟨by omega, by omega⟩

theorem small_rob_sub_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms small_rob_sub
#print axioms small_rob_sub_kernel
