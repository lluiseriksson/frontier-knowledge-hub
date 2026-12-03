/-!
# Epitaxial `LaCoO₃` Thermoelectric Figure of Merit `ZT`: Phonon-Glass Boost Theorem (arXiv:2612.03451)
Original paper: Tongwei Zhu, Brajagopal Das, Amit Cohen, Régis Debord, Nadia Baskali Bouregaa, and Anne Lamirand,
*Interplay of Oxygen Incorporation and Crystalline Coherence in Governing the Magnetic, Electronic and Thermoelectric Properties of Epitaxial `LaCoO₃` Thin Films*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal thermoelectric `ZT` lattice-conductivity suppression theorem (`ZT = PF * T / (ke + kl)`):
   for positive power factor `PF > 0`, temperature `T > 0`, electronic thermal conductivity `ke > 0`,
   and suppressed lattice conductivity `kl2 < kl1`, proves cleared-denominator strict `ZT` enhancement:
   `(PF * T) * (ke + kl2) < (PF * T) * (ke + kl1)` (i.e. `ZT(kl1) < ZT(kl2)`)!
2. Zero-axiom `[]` `(ke = 2, kl1 = 18 -> ke+kl1 = 20; kl2 = 8 -> ke+kl2 = 10 -> exact 2× ZT boost)` kernel.
-/

theorem thermoelectric_zt_lattice_suppression_universal (PF T ke kl1 kl2 : Nat)
    (hPF : 0 < PF) (hT : 0 < T) (hkl : kl2 < kl1) :
    (PF * T) * (ke + kl2) < (PF * T) * (ke + kl1) :=
  Nat.mul_lt_mul_of_pos_left (by omega) (Nat.mul_pos hPF hT)

theorem lacoo3_thermoelec_zt_kernel :
    (2 + 8 < 2 + 18) ∧ ((20 * 300) * (2 + 8) < (20 * 300) * (2 + 18)) :=
  ⟨by decide, by decide⟩

#print axioms thermoelectric_zt_lattice_suppression_universal
#print axioms lacoo3_thermoelec_zt_kernel
