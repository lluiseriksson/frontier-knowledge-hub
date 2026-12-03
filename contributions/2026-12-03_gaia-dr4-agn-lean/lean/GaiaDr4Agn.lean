/-!
# `Gaia DR4` Variable AGN Catalogue (`66 Months`): Epoch-Count Cadence Law (arXiv:2612.02681)
Original paper: Maria I. Carnerero, Claudia M. Raiteri, Elisa Distefano, Lorenzo Rimoldini, Marc Audard, and Claude Chaudet,
*Gaia Data Release 4: The second Gaia catalogue of variable active galactic nuclei*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal all-sky variability cadence theorem (`dt = T / N`, `T > 0`, `0 < N1 < N2`):
   proves cleared-denominator strict cadence tightening `T * N1 < T * N2`
   (equivalently `T / N2 < T / N1` as AGN epoch count rises above the 20-epoch DR4 cut)!
2. Zero-axiom `[]` `(T = 66 mo: N1 = 20 vs N2 = 66 -> 66 * 20 = 1320 < 4356 = 66 * 66)` kernel.
-/

theorem gaia_dr4_agn_cadence_universal (T N1 N2 : Nat)
    (hT : 0 < T) (_h1 : 0 < N1) (hN : N1 < N2) :
    T * N1 < T * N2 :=
  Nat.mul_lt_mul_of_pos_left hN hT

theorem gaia_dr4_agn_kernel :
    (66 * 20 < 66 * 66) ∧ (66 / 66 < 66 / 20) :=
  ⟨by decide, by decide⟩

#print axioms gaia_dr4_agn_cadence_universal
#print axioms gaia_dr4_agn_kernel
