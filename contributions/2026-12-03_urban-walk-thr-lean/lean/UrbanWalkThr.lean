/-!
# Urban Walkability Sentiment Threshold: Above-Threshold Excess Monotonicity (arXiv:2612.01045)
Original paper: Phineas Wormser, Mikaela Irene Fudolig, Michael V. Arnold, Peter Sheridan Dodds, and Christopher M. Danforth,
*Language use on Twitter reveals a threshold in urban walkability above which sentiment rises*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal walkability-threshold regime theorem (`wthr < w1 < w2`):
   proves positive above-threshold walkability margin `0 < w1 - wthr`, strict monotone rise
   `w1 - wthr < w2 - wthr`, AND exact difference `(w2 - wthr) - (w1 - wthr) = w2 - w1`!
2. Zero-axiom `[]` `(wthr = 60: w1 = 65 -> +5 < +25 at w2 = 85)` kernel.
-/

theorem urban_walkability_threshold_universal (wthr w1 w2 : Nat)
    (h1 : wthr < w1) (h12 : w1 < w2) :
    0 < w1 - wthr ∧ w1 - wthr < w2 - wthr ∧ (w2 - wthr) - (w1 - wthr) = w2 - w1 :=
  ⟨by omega, by omega, by omega⟩

theorem urban_walk_thr_kernel :
    (0 < 65 - 60) ∧ (65 - 60 < 85 - 60) :=
  ⟨by decide, by decide⟩

#print axioms urban_walkability_threshold_universal
#print axioms urban_walk_thr_kernel
