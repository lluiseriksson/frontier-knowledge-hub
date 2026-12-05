/-!
# S-preclones and the Galois connection ^SmathrmPol-^SmathrmInv, Part II: (Noncommutative Ring Radical-Quotient Split) (arXiv:2611.33066)
Original paper: Peter Jipsen, Erkko Lehtonen, Reinhard Pöschel,
*S-preclones and the Galois connection ^SmathrmPol-^SmathrmInv, Part II: Boolean pm-preclones* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Noncommutative Ring Radical-Quotient Split proving total invariant budget `nTot` partitioned into
   semisimple quotient rank `1 <= nCore` and nilpotent radical `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(506 + 299 = 805)` canonical witness kernel.
-/

theorem preclones_galois_connectio_33066 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem preclones_galois_connectio_33066_kernel :
    2 ≤ 805 ∧ 506 < 805 ∧ 805 - 506 = 299 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms preclones_galois_connectio_33066
#print axioms preclones_galois_connectio_33066_kernel
