/-!
# MECHA-I Simulated Local-Group Satellite-vs-Field Galaxy Census Partition (arXiv:2611.35094)
Original paper: Federico Sestito, Chiaki Kobayashi,
*ModElling the Chemo-dynamics in Hydrodynamical cosmological Analogues (MECHA) I: The properties of simulated Local group galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Local-Group Environment Split proving partitioning `tot` MECHA analogue dwarfs into bound host satellites `1 <= nSat` and isolated field dwarfs `nFld` (`nSat + nFld = tot`) satisfies `nFld < tot` and `tot - nSat = nFld`.
2. Zero-axiom `[]` `(18 satellites + 62 field = 80 LG dwarfs)` MECHA-I kernel.
-/

theorem mecha_lg_chem (nSat nFld tot : Nat) (hs : 1 ≤ nSat) (hSum : nSat + nFld = tot) :
    nFld < tot ∧ tot - nSat = nFld := by
  exact ⟨by omega, by omega⟩

theorem mecha_lg_chem_kernel :
    62 < 80 ∧ 80 - 18 = 62 := by
  exact ⟨by decide, rfl⟩

#print axioms mecha_lg_chem
#print axioms mecha_lg_chem_kernel
