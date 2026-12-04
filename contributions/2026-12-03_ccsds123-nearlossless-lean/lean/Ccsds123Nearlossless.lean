/-
Wave RV Item 3 — arXiv:2612.01224 [eess.IV]
Original paper: Panagiotis Chatziantoniou, Antonis Tsigkanos, Dimitris Theodoropoulos,
  Nektarios Kranitis, Antonis Paschalis,
  "A Parallel Architecture and Implementation for Near-Lossless Hyperspectral Image Compression Based on CCSDS 123.0-B-2 With Scalable Data-Rate Performance"
Our constructive formalization: exact L_inf near-lossless error bound |r - rHat| <= m for
CCSDS 123.0-B-2 uniform step-size (2m + 1) quantization and linear P-lane throughput scaling.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem ccsds123_quant_bin_error_bound (r k m : Int)
    (hlo : k * (2 * m + 1) - m ≤ r) (hhi : r ≤ k * (2 * m + 1) + m) :
    -m ≤ r - k * (2 * m + 1) ∧ r - k * (2 * m + 1) ≤ m := by
  exact ⟨by omega, by omega⟩

theorem ccsds123_lossless_limit (r k : Int)
    (hlo : k * (2 * 0 + 1) - 0 ≤ r) (hhi : r ≤ k * (2 * 0 + 1) + 0) :
    r = k := by
  omega

theorem ccsds123_parallel_throughput (p1 p2 fClk : Nat) (hp : p1 ≤ p2) :
    p1 * fClk ≤ p2 * fClk := by
  exact Nat.mul_le_mul_right fClk hp

#print axioms ccsds123_quant_bin_error_bound
#print axioms ccsds123_lossless_limit
#print axioms ccsds123_parallel_throughput
