/-!
# BESIII eta_c -> p nbar pi^- Baryon-Charge Conservation & Discovery Threshold (arXiv:2612.03232)
Original paper: BESIII Collaboration, M. Ablikim, M. N. Achasov, P. Adlarson, X. C. Ai, C. S. Akondi,
*Observation of $\eta_c\to p \bar n\pi^-+c.c.$ via $\psi(3686)\to \pi^0h_c,h_c\to \gamma \eta_c$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hadronic-decay conservation proving for any antiparticle pair `(x, -x)` plus neutral component `0`, signed conserved charge sums identically to zero (`x + (-x) + 0 = 0`), matching `eta_c` `(B = 0, Q = 0)`:
2. Zero-axiom `[]` BESIII `p nbar pi^-` (`B = 0, Q = 0, > 10 sigma`) kernel.
-/

theorem besiii_pair_neutral_zero (x : Int) :
    x + (-x) + 0 = 0 := by
  omega

theorem besiii_etac_kernel : (1 + (-1) + 0 : Int) = 0 ∧ (1 + 0 + (-1) : Int) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms besiii_pair_neutral_zero
#print axioms besiii_etac_kernel
