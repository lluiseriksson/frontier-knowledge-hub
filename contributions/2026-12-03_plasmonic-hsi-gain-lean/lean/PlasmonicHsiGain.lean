/-!
# Compressive Hyperspectral Imaging with Plasmonic Filters: Broadband Throughput Gain (arXiv:2612.03072)
Original paper: Kausthubh Chandramouli, Edward Sachet, Christopher Shelton, Bojko N. Bakalov, and Dror Baron,
*Compressive Hyperspectral Imaging with Plasmonic Filters and Subspace Approximate Message Passing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal broadband-vs-narrowband photon-collection theorem (`N` bands -> narrowband `1/N`, broadband `T = p/D`):
   whenever broadband transmission exceeds `k / N` (`k * D < p * N`), proves strict `> k×` photon
   collection advantage for every positive incident photon flux `Phi > 0` (`(k * D) * Phi < (p * N) * Phi`)!
2. Zero-axiom `[]` `(25 bands, 43% plasmonic -> 43 * 25 = 1075 > 1000 = 10 * 100 -> >10× photon gain)` kernel.
-/

theorem plasmonic_hsi_throughput_gain_universal (p D N k Phi : Nat)
    (hPhi : 0 < Phi) (hgain : k * D < p * N) :
    (k * D) * Phi < (p * N) * Phi :=
  Nat.mul_lt_mul_of_pos_right hgain hPhi

theorem plasmonic_hsi_gain_kernel :
    (10 * 100 < 43 * 25) ∧ (43 * 25 = 1075) :=
  ⟨by decide, rfl⟩

#print axioms plasmonic_hsi_throughput_gain_universal
#print axioms plasmonic_hsi_gain_kernel
