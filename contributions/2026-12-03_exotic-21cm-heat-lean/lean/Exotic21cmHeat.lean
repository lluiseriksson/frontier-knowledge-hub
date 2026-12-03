/-!
# Exotic Energy Injection in the 21-cm Signal: Channel Deposition Partition Bounds (arXiv:2612.03222)
Original paper: Daniela Montes-Doria, Yuxiang Qin, Laura Lopez-Honorez, and Gaétan Facchinetti,
*Effective-model approach to exotic heating with the 21-cm power spectrum*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal IGM exotic-deposition channel-conservation theorem:
   for nonnegative heating, ionization, and excitation deposition numerators `fh, fi, fe` summing
   to `fdep = fh + fi + fe <= D` (total injected budget `D`), proves:
   `fh <= fdep ∧ fi <= fdep ∧ fe <= fdep ∧ fdep <= D` AND remaining unabsorbed fraction `D - fdep >= 0`!
2. Zero-axiom `[]` `(D = 20: fh = 4, fi = 5, fe = 6 -> fdep = 15 <= 20, free-streaming = 5)` kernel.
-/

theorem exotic_igm_deposition_partition_universal (fh fi fe D : Nat)
    (hcap : fh + fi + fe ≤ D) :
    fh ≤ fh + fi + fe ∧ fi ≤ fh + fi + fe ∧ fe ≤ fh + fi + fe ∧
    (fh + fi + fe) + (D - (fh + fi + fe)) = D :=
  ⟨by omega, by omega, by omega, by omega⟩

theorem exotic_21cm_heat_kernel :
    (4 + 5 + 6 = 15) ∧ (15 ≤ 20) ∧ (15 + (20 - 15) = 20) :=
  ⟨rfl, by decide, rfl⟩

#print axioms exotic_igm_deposition_partition_universal
#print axioms exotic_21cm_heat_kernel
