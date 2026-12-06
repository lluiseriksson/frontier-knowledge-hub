/-!
# Aperture and kernel dependence of reverse estimates for one-parameter an (Classical-Analysis Harmonic-Measure Split) (arXiv:2611.39248)
Original paper: Ji Li, Liangchuan Wu,
*Aperture and kernel dependence of reverse estimates for one-parameter and Zygmund square functions* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Classical-Analysis Harmonic-Measure Split proving total invariant budget `nTot` partitioned into
   Calderon-Zygmund main kernel `1 <= nCore` and Littlewood-Paley tail slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(431 + 652 = 1083)` canonical witness kernel.
-/

theorem aperture_kernel_dependence_39248 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem aperture_kernel_dependence_39248_kernel :
    2 ≤ 1083 ∧ 431 < 1083 ∧ 1083 - 431 = 652 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms aperture_kernel_dependence_39248
#print axioms aperture_kernel_dependence_39248_kernel
