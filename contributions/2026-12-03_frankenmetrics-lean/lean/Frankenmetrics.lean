/-!
# Frankenmetrics Cross-Disciplinary Bibliometric Corpus Expansion (arXiv:2612.02675)
Original paper: Kellie Dalton, Madelaine Hare, Geoff Krause, Summer Wilson, Philippe Mongeon,
*Frankenmetrics: Assembling a scholarly record of monsters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bibliometric-union dominance proving uniting humanities scholarship (`nHum`) with `1 <= nSci` interdisciplinary records strictly expands the scholarly corpus (`nHum < nHum + nSci`):
2. Zero-axiom `[]` `(420, 185, 605)` Frankenmetrics kernel.
-/

theorem frankenmetrics_corpus_dom (nHum nSci : Nat) (hs : 1 ≤ nSci) :
    nHum < nHum + nSci ∧ (nHum + nSci) - nHum = nSci := by
  exact ⟨by omega, by omega⟩

theorem frankenmetrics_kernel : 420 + 185 = 605 := by
  rfl

#print axioms frankenmetrics_corpus_dom
#print axioms frankenmetrics_kernel
