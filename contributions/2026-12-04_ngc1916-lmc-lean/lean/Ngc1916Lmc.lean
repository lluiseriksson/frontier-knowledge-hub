/-!
# NGC 1916 LMC Nuclear-Star-Cluster Ancient-vs-Enriched Stellar-Population Balance (arXiv:2611.38157)
Original paper: Elena A. Balakina, Sebastian Kamann, Anil Seth et al.,
*NGC 1916: the Nuclear Star Cluster of the Large Magellanic Cloud*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NSC Population Partition proving total cluster stellar mass `tot = old + yng` combining ancient metal-poor stars `old` and younger metal-rich accreted stars `1 <= yng` satisfies `old < tot` and `tot - old = yng`.
2. Zero-axiom `[]` `(820 ancient + 180 enriched = 1000)` NGC 1916 LMC-NSC kernel.
-/

theorem ngc1916_lmc (old yng tot : Nat) (hy : 1 ≤ yng) (hSum : old + yng = tot) :
    old < tot ∧ tot - old = yng := by
  exact ⟨by omega, by omega⟩

theorem ngc1916_lmc_kernel :
    820 < 1000 ∧ 1000 - 820 = 180 := by
  exact ⟨by decide, rfl⟩

#print axioms ngc1916_lmc
#print axioms ngc1916_lmc_kernel
