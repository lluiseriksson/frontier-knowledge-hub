/-!
# Polanyi-Nonaka Tacit-to-Explicit Externalization Conservation (arXiv:2612.01839)
Original paper: Malte Rolf Teichmann, Norbert Gronau, Virginie Lettkemann,
*What Should AI-Based Knowledge Systems Actually Capture? Rethinking Michael Polanyi's and Ikujiro Nonaka's & Hirotaka Takeuchi's concept of Tacit Knowledge as a Prerequisite for System Design and Usage*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal externalization-transfer invariant proving codifying `d <= kTacit` tacit knowledge units into explicit artifacts preserves total organizational knowledge inventory (`(kTacit - d) + (kExp + d) = kTacit + kExp`):
2. Zero-axiom `[]` `(60, 40, 15)` tacit-explicit kernel.
-/

theorem tacit_externalize_cons (kTacit kExp d : Nat) (h : d ≤ kTacit) :
    (kTacit - d) + (kExp + d) = kTacit + kExp := by
  omega

theorem tacit_externalize_kernel : (60 - 15) + (40 + 15) = 100 ∧ 60 + 40 = 100 := by
  exact ⟨rfl, rfl⟩

#print axioms tacit_externalize_cons
#print axioms tacit_externalize_kernel
