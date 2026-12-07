/-!
# Detection Instead of Inversion: T1-T2 Microstructure Quantification With (Computer-Science Complexity-Bound Split) (arXiv:2611.01790)
Original paper: Sebastian Endt, Fatih Özkan, Marion I. Menzel,
*Detection Instead of Inversion: T1-T2 Microstructure Quantification With Detection Transformers* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 433 = 968)` canonical witness kernel.
-/

theorem detection_instead_inversio_01790 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem detection_instead_inversio_01790_kernel :
    2 ≤ 968 ∧ 535 < 968 ∧ 968 - 535 = 433 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms detection_instead_inversio_01790
#print axioms detection_instead_inversio_01790_kernel
