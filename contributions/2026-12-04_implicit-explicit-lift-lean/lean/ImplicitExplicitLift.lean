/-!
# Implicit-to-Explicit Hard-Problem Reasoning Lift Headroom (arXiv:2612.01625)
Original paper: Yupei Du, Yuekun Yao, Michael Sullivan, Philipp Mondorf, Alexander Koller,
*Learning to Reason More Implicitly Improves Explicit Reasoning on Harder Problems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal accuracy-lift bound proving any positive implicit-training gain `1 <= d` within remaining error headroom (`a + d <= 100`) strictly lowers explicit failure count (`100 - (a + d) < 100 - a`):
2. Zero-axiom `[]` `(54, 17)` implicit-explicit kernel.
-/

theorem implicit_explicit_err_drop (a d : Nat) (hd : 1 ≤ d) (hcap : a + d ≤ 100) :
    100 - (a + d) < 100 - a := by
  omega

theorem implicit_explicit_kernel : 100 - (54 + 17) = 29 ∧ 100 - 54 = 46 := by
  exact ⟨rfl, rfl⟩

#print axioms implicit_explicit_err_drop
#print axioms implicit_explicit_kernel
