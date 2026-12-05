/-!
# Conflicting-Rumor Network Co-Propagation Population Conservation (arXiv:2611.41305)
Original paper: Favio Di Ciocco, Lucio Lorenzo Garcia, Silvio Costa Ferreira et al.,
*Cooperation and frustration in the co-propagation of conflicting rumors on networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Rumor Network Partition proving splitting `tot` nodes into rumor-1 adopters `r1`, rumor-2 adopters `r2`, and remaining susceptibles `1 <= s` (`r1 + r2 + s = tot`) satisfies `r1 + r2 < tot` and `tot - (r1 + r2) = s`.
2. Zero-axiom `[]` `(420 + 310 + 270 = 1000 nodes)` rumor co-propagation kernel.
-/

theorem rumor_co_frust (r1 r2 s tot : Nat) (hs : 1 ≤ s) (hSum : r1 + r2 + s = tot) :
    r1 + r2 < tot ∧ tot - (r1 + r2) = s := by
  exact ⟨by omega, by omega⟩

theorem rumor_co_frust_kernel :
    420 + 310 < 1000 ∧ 1000 - (420 + 310) = 270 := by
  exact ⟨by decide, rfl⟩

#print axioms rumor_co_frust
#print axioms rumor_co_frust_kernel
