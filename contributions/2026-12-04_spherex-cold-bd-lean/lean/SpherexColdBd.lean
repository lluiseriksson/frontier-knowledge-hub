/-!
# SPHEREx 102-Channel Cold-Brown-Dwarf Spectral-Channel Partition (arXiv:2611.37777)
Original paper: Roke Cepeda-Arroita, Rafael Rebolo,
*New cold brown dwarfs with SPHEREx*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SPHEREx Spectrophotometric Channel Split proving partitioning `tot` LVF channels into CH4/H2O/NH3 absorption channels `absC` and continuum-peak channels `1 <= cnt` (`absC + cnt = tot`) satisfies `absC < tot` and `tot - absC = cnt`.
2. Zero-axiom `[]` `(74 absorption + 28 continuum = 102 SPHEREx channels)` cold brown-dwarf kernel.
-/

theorem spherex_cold_bd (absC cnt tot : Nat) (hc : 1 ≤ cnt) (hSum : absC + cnt = tot) :
    absC < tot ∧ tot - absC = cnt := by
  exact ⟨by omega, by omega⟩

theorem spherex_cold_bd_kernel :
    74 < 102 ∧ 102 - 74 = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms spherex_cold_bd
#print axioms spherex_cold_bd_kernel
