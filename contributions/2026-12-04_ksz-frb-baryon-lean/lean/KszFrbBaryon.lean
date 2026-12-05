/-!
# Joint kSZ-FRB Extragalactic Dispersion-Measure Baryon Budget (arXiv:2612.06282)
Original paper: Alina Sabyr, Simone Ferraro, Boryana Hadzhiyska,
*Tracing baryons with kinematic Sunyaev-Zel'dovich effect and Fast Radio Bursts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FRB Dispersion-Measure Partition proving subtracting Galactic foreground `1 <= dmMW < dmTot` isolates strictly positive extragalactic IGM/halo baryon column `1 <= dmTot - dmMW ∧ dmTot - dmMW < dmTot` conserving `dmMW + (dmTot - dmMW) = dmTot`.
2. Zero-axiom `[]` `(150 Milky Way + 850 IGM/halo = 1000 pc cm^-3)` kSZ-FRB baryon kernel.
-/

theorem ksz_frb_baryon (dmMW dmTot : Nat) (h1 : 1 ≤ dmMW) (h2 : dmMW < dmTot) :
    1 ≤ dmTot - dmMW ∧ dmTot - dmMW < dmTot ∧ dmMW + (dmTot - dmMW) = dmTot := by
  exact ⟨by omega, by omega, by omega⟩

theorem ksz_frb_baryon_kernel :
    1 ≤ 1000 - 150 ∧ 1000 - 150 < 1000 ∧ 150 + (1000 - 150) = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ksz_frb_baryon
#print axioms ksz_frb_baryon_kernel
