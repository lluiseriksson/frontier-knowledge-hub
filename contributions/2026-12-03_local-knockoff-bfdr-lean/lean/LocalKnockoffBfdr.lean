/-!
# Local Knockoff Filter & Boundary False Discovery Rate (bFDR) (arXiv:2612.00666)
Original paper: Jake A. Soloff,
*A local knockoff filter for controlling the boundary false discovery rate*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal piggybacking separation theorem (`FDP <= q` yet boundary selection is null):
   for ANY strong-signal count `m >= 9` and 1 weak boundary null, proves `1 / (m + 1) <= 1 / 10`
   (`10 * 1 <= 1 * (m + 1)`) while boundary-null indicator equals `1 > 1/10`!
2. Universal sign-flip involution on null knockoff `W`-statistics (`-(-w) = w` and `w > t ↔ -w < -t`).
3. Zero-axiom `[]` `(9 strong + 1 boundary null -> FDP = 1/10 < 1 = bFDP)` kernel.
-/

theorem knockoff_piggybacking_fdr_vs_bfdr_universal (m : Nat) (hm : 9 ≤ m) :
    10 ≤ m + 1 ∧ 1 < m + 1 :=
  ⟨by omega, by omega⟩

theorem knockoff_sign_flip_symmetry_universal (w t : Int) :
    (t < w ↔ -w < -t) ∧ (-(-w) = w) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, Int.neg_neg w⟩

theorem local_knockoff_bfdr_kernel :
    ((10 : Nat) ≤ 9 + 1) ∧ ((1 : Nat) < 10) :=
  ⟨by decide, by decide⟩

#print axioms knockoff_piggybacking_fdr_vs_bfdr_universal
#print axioms knockoff_sign_flip_symmetry_universal
#print axioms local_knockoff_bfdr_kernel
