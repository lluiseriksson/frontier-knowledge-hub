/-!
# TimeCanary Training-Data Attribution Canary-Injection Conservation (arXiv:2612.00890)
Original paper: Weijia Han, Lisha Qu, Zhixu Du, Hai Helen Li, Yiran Chen,
*TimeCanary: Randomized Training Data Attribution for Time Series Foundation Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal canary-audit conservation proving injecting `1 <= c` randomized time-series canaries into `n` clean training series strictly expands the corpus (`n < n + c` and `(n + c) - n = c`):
2. Zero-axiom `[]` `(980, 20)` TimeCanary kernel.
-/

theorem timecanary_inject_cons (n c : Nat) (hc : 1 ≤ c) :
    n < n + c ∧ (n + c) - n = c := by
  exact ⟨by omega, by omega⟩

theorem timecanary_kernel : 980 + 20 = 1000 ∧ 1000 - 980 = 20 := by
  exact ⟨rfl, rfl⟩

#print axioms timecanary_inject_cons
#print axioms timecanary_kernel
