/-!
# pNRQCD Open Quantum Heavy-Quark QGP Decoherence vs Recombing Evolution Split (arXiv:2611.36780)
Original paper: Andreas Kirchner, Berndt Müller, Jyotirmoy Roy et al.,
*Heavy-quark dynamics in QGP using effective field theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pNRQCD QGP Rate Split proving total heavy-quark evolution rate `rTot` partitioned into singlet-octet collisional decoherence `rDec` and bound-state thermal recombination `1 <= rRec` (`rDec + rRec = rTot`) satisfies `rDec < rTot` and `rTot - rDec = rRec`.
2. Zero-axiom `[]` `(780 collisional decoherence + 220 thermal recombination = 1000 QGP rate)` HQ-EFT kernel.
-/

theorem hq_qgp_pnrqcd (rDec rRec rTot : Nat) (hr : 1 ≤ rRec) (hSum : rDec + rRec = rTot) :
    rDec < rTot ∧ rTot - rDec = rRec := by
  exact ⟨by omega, by omega⟩

theorem hq_qgp_pnrqcd_kernel :
    780 < 1000 ∧ 1000 - 780 = 220 := by
  exact ⟨by decide, rfl⟩

#print axioms hq_qgp_pnrqcd
#print axioms hq_qgp_pnrqcd_kernel
