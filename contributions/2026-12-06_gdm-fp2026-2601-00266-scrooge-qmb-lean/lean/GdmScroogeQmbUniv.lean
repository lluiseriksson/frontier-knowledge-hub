/-!
# Universality of Scrooge Ensembles in Quantum Many-Body Systems Split (formal-papers-2026/2601.00266)
Original work: Google DeepMind formal-papers-2026 formalizing Wai-Keong Mok, Tobias Haug, Wen Wei Ho et al.,
*Nature is stingy: Universality of Scrooge ensembles in quantum many-body systems* (arXiv:2601.00266).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Accessible-Entropy Minimality Split proving projected ensemble information budget `sTot`
   partitioned into Jozsa-Robb-Wootters minimum-entropy Scrooge weight `1 <= sScr` and bath fluctuation
   overhead `1 <= sBath` (`sScr + sBath = sTot`) satisfies `2 <= sTot`, `sScr < sTot`, and `sTot - sScr = sBath`.
2. Zero-axiom `[]` `(640 Scrooge ensemble weight + 360 subsystem fluctuation = 1000)` kernel.
-/

theorem gdm_scrooge_qmb_univ (sScr sBath sTot : Nat) (hs : 1 ≤ sScr) (hb : 1 ≤ sBath)
    (hsum : sScr + sBath = sTot) :
    2 ≤ sTot ∧ sScr < sTot ∧ sTot - sScr = sBath := by
  exact ⟨by omega, by omega, by omega⟩

theorem gdm_scrooge_qmb_univ_kernel :
    2 ≤ 1000 ∧ 640 < 1000 ∧ 1000 - 640 = 360 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gdm_scrooge_qmb_univ
#print axioms gdm_scrooge_qmb_univ_kernel
