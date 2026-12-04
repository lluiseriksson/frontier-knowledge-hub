/-!
# 48LawsBench Machiavellian Advice Mitigation Safety-Rate Equivalence (arXiv:2612.02409)
Original paper: Maciej Besta, Robert Gerstenberger, Iris Zoder, Konrad Patynski, Tommaso Kilian Sciolla, Felix Zimmer,
*The 48 Laws of LLM Power: Benchmarking and Mitigating Machiavellian Agent Advice*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 48-law mitigation conservation proving under fixed benchmark size `r + d + c = n`, reducing Machiavellian compliance (`c1 < c0`) strictly increases safe refusal+deflection (`r0 + d0 < r1 + d1`):
2. Zero-axiom `[]` 48-law mitigation kernel.
-/

theorem laws48_mitigation_safe_gain (r0 d0 c0 r1 d1 c1 n : Nat)
    (h0 : r0 + d0 + c0 = n) (h1 : r1 + d1 + c1 = n) (hc : c1 < c0) :
    r0 + d0 < r1 + d1 := by
  omega

theorem laws48_kernel : 20 + 8 < 34 + 10 ∧ 34 + 10 + 4 = 48 := by
  exact ⟨by decide, rfl⟩

#print axioms laws48_mitigation_safe_gain
#print axioms laws48_kernel
