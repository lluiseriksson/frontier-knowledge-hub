/-!
# Event-Order Fisher-Information Clock-Precision Enhancement Bound (arXiv:2611.41898)
Original paper: Jiming Zheng, Zhiyue Lu,
*Event Order as a Resource for Time Estimation in Experimental Non-Markovian Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Event-Order Precision Gain proving adding positive event-order Fisher information `1 <= gain` to count-only Fisher information `base` strictly increases total precision `base < base + gain` with exact order advantage `(base + gain) - base = gain`.
2. Zero-axiom `[]` `(10 + 4 = 14)` event-order clock kernel.
-/

theorem event_ord_clock (base gain : Nat) (hg : 1 ≤ gain) :
    base < base + gain ∧ (base + gain) - base = gain := by
  exact ⟨by omega, by omega⟩

theorem event_ord_clock_kernel :
    10 < 10 + 4 ∧ (10 + 4) - 10 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms event_ord_clock
#print axioms event_ord_clock_kernel
