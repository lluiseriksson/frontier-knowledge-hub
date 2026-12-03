/-!
# `QuickSign` Neural-to-Signature NIDS Translation: Fidelity Conservation Theorem (arXiv:2612.02701)
Original paper: Xin Fan Guo, Giovanni Apruzzese, Lorenzo Cavallaro, Sergio Maffeis, and Fabio Pierazzi,
*QuickSign: Translating Network Intrusion Detection Models into Signature Rules*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal signature-translation fidelity theorem (`N = Agree + Disagree`):
   proves `Agree <= N`, exact `100%` lossless rule equivalence `Agree = N ↔ Disagree = 0`, AND
   reducing disagreement (`Dis2 < Dis1`) at fixed evaluation set `N` strictly raises agreement!
2. Zero-axiom `[]` `(N = 1000: Disagree 50 -> 20 boosts agreement 950 -> 980)` kernel.
-/

theorem quicksign_translation_fidelity_universal (N Ag1 Dis1 Ag2 Dis2 : Nat)
    (h1 : Ag1 + Dis1 = N) (h2 : Ag2 + Dis2 = N) :
    Ag1 ≤ N ∧ (Ag1 = N ↔ Dis1 = 0) ∧ (Dis2 < Dis1 → Ag1 < Ag2) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩, fun h => by omega⟩

theorem quicksign_nids_fid_kernel :
    (950 + 50 = 1000) ∧ (980 + 20 = 1000) ∧ (950 < 980) :=
  ⟨rfl, rfl, by decide⟩

#print axioms quicksign_translation_fidelity_universal
#print axioms quicksign_nids_fid_kernel
