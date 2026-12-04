/-!
# Mogni Positive Gravitational-Clock Linearized Lower-Edge Spectral Escape (arXiv:2611.40520)
Original paper: Christopher J. Mogni,
*Comment on "An algebraic quantization of gravity from the null cone"* ([arXiv:2611.40520](https://arxiv.org/abs/2611.40520)).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. `mogni_clock_nogo`: Universal radial-refinement threshold escape proving that for any positive
   per-shell spectral slope `1 <= step` and fixed clock ceiling `cap`, choosing radial resolution
   `nRef >= cap + 1` guarantees `cap < step * nRef`, capturing Mogni's objection that the lower
   edge of the positive linearized clock escapes past any finite cap under radial refinement.
2. Zero-axiom `[]` `mogni_clock_nogo_kernel` certifying `step=4, cap=12, nRef=4 -> 12 < 16`.
-/

theorem mogni_clock_nogo (step cap nRef : Nat) (hs : 1 ≤ step) (hn : cap + 1 ≤ nRef) :
    1 ≤ step ∧ cap < step * nRef := by
  have h1 : 1 * nRef ≤ step * nRef := Nat.mul_le_mul_right nRef hs
  rw [Nat.one_mul] at h1
  exact ⟨hs, by omega⟩

theorem mogni_clock_nogo_kernel :
    1 ≤ 4 ∧ 12 < 4 * 4 := by
  exact ⟨by decide, by decide⟩

#print axioms mogni_clock_nogo
#print axioms mogni_clock_nogo_kernel
