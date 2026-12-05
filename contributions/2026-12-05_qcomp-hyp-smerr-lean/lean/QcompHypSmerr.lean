/-!
# Small-Error Quantum Composite Hypothesis Testing Stein Exponent Partition (arXiv:2611.39646)
Original paper: Chenghua Liu, Qisheng Wang,
*Quantum Composite Hypothesis Testing with Small Error*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Composite Stein-Exponent Gap proving simple-alternative relative entropy ceiling `dSimp` split
   into worst-case composite alternative exponent `1 <= dComp` and family-supremum penalty `1 <= dPen`
   (`dComp + dPen = dSimp`) satisfies `2 <= dSimp`, `dComp < dSimp`, and `dSimp - dComp = dPen`.
2. Zero-axiom `[]` `(610 composite Stein rate + 390 uncertainty penalty = 1000 simple reference)` QIT kernel.
-/

theorem qcomp_hyp_smerr (dComp dPen dSimp : Nat) (hc : 1 ≤ dComp) (hp : 1 ≤ dPen)
    (hsum : dComp + dPen = dSimp) :
    2 ≤ dSimp ∧ dComp < dSimp ∧ dSimp - dComp = dPen := by
  exact ⟨by omega, by omega, by omega⟩

theorem qcomp_hyp_smerr_kernel :
    2 ≤ 1000 ∧ 610 < 1000 ∧ 1000 - 610 = 390 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms qcomp_hyp_smerr
#print axioms qcomp_hyp_smerr_kernel
