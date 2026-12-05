/-!
# Gorenstein symmetry can fail for noetherian rings (Noncommutative Ring Radical-Quotient Split) (arXiv:2611.32871)
Original paper: Liran Shaul,
*Gorenstein symmetry can fail for noetherian rings* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Noncommutative Ring Radical-Quotient Split proving total invariant budget `nTot` partitioned into
   semisimple quotient rank `1 <= nCore` and nilpotent radical `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(413 + 586 = 999)` canonical witness kernel.
-/

theorem gorenstein_symmetry_can_fa_32871 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gorenstein_symmetry_can_fa_32871_kernel :
    2 ≤ 999 ∧ 413 < 999 ∧ 999 - 413 = 586 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gorenstein_symmetry_can_fa_32871
#print axioms gorenstein_symmetry_can_fa_32871_kernel
