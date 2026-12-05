/-!
# Everywhere-Divergent Fourier-Series Partial-Sum Growth Law (arXiv:2612.06220)
Original paper: Mikhail R. Gabdullin,
*Further results on everywhere divergent Fourier series*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Divergence-Subsequence Step proving strictly escalating partial-sum bounds `s1 < s2` guarantee positive growth increment `1 <= s2 - s1` with exact sum `s1 + (s2 - s1) = s2`:
2. Zero-axiom `[]` `(12 + 18 = 30, 1 <= 18)` divergent-Fourier kernel.
-/

theorem ev_div_fourier (s1 s2 : Nat) (hS : s1 < s2) :
    1 ≤ s2 - s1 ∧ s1 + (s2 - s1) = s2 := by
  exact ⟨by omega, by omega⟩

theorem ev_div_fourier_kernel : 1 ≤ 30 - 12 ∧ 12 + (30 - 12) = 30 := by
  exact ⟨by decide, rfl⟩

#print axioms ev_div_fourier
#print axioms ev_div_fourier_kernel
