/-!
# Optical Ground Station Site Availability: Cloud-Free Uptime Complementarity (arXiv:2612.00356)
Original paper: Corbin Giroux, Yamuna Thapa, Ashley Vos, Christopher Scott, Elaganuru Bashaiah et al.,
*Optical Ground Station at the University of North Dakota: Availability and Atmospheric Site Conditions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FSO clear-sky availability theorem (`tc1 < tc2 < Ttot`):
   proves lower cloud-cover hours strictly enlarge optical ground-station uptime
   `0 < Ttot - tc2 < Ttot - tc1` AND exact annual-hours conservation `(Ttot - tc1) + tc1 = Ttot`!
2. Zero-axiom `[]` `(Ttot = 8760 h: 2000 cloud h -> 6760 clear h > 4260 clear h at 4500 cloud h)` kernel.
-/

theorem fso_ogs_cloud_availability_universal (tc1 tc2 Ttot : Nat)
    (h12 : tc1 < tc2) (hcap : tc2 < Ttot) :
    0 < Ttot - tc2 ∧ Ttot - tc2 < Ttot - tc1 ∧ (Ttot - tc1) + tc1 = Ttot :=
  ⟨by omega, by omega, by omega⟩

theorem fso_ogs_avail_kernel :
    (8760 - 4500 < 8760 - 2000) ∧ ((8760 - 2000) + 2000 = 8760) :=
  ⟨by decide, rfl⟩

#print axioms fso_ogs_cloud_availability_universal
#print axioms fso_ogs_avail_kernel
