/-!
# CityPedia Amortized Mask-Grounded Urban Video Archive Speedup (arXiv:2612.00548)
Original paper: Ruixuan Zhang, Juexiao Zhang, Zerun Liu, Kaan Ozbay, Chen Feng,
*CityPedia: Mask-Grounded Concept Acquisition for Urban Visual Analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal amortized-indexing dominance proving one-time encoding plus `q` lightweight mask queries (`fEnc + q * mMatch`) strictly beats `q` full archive rescans (`q * fEnc`) whenever `q * mMatch < (q - 1) * fEnc`:
2. Zero-axiom `[]` 50-query urban archive speedup kernel.
-/

theorem citypedia_amortized_beats_rescan (fEnc q mMatch : Nat)
    (hq : 1 ≤ q) (hwin : q * mMatch < (q - 1) * fEnc) :
    fEnc + q * mMatch < q * fEnc := by
  have h1 : fEnc + (q - 1) * fEnc = q * fEnc := by
    have h1f : 1 * fEnc + (q - 1) * fEnc = (1 + (q - 1)) * fEnc := (Nat.add_mul 1 (q - 1) fEnc).symm
    have hq1 : 1 + (q - 1) = q := by omega
    rw [hq1, Nat.one_mul] at h1f
    exact h1f
  omega

theorem citypedia_kernel : 10000 + 50 * 500 < 50 * 10000 := by
  decide

#print axioms citypedia_amortized_beats_rescan
#print axioms citypedia_kernel
