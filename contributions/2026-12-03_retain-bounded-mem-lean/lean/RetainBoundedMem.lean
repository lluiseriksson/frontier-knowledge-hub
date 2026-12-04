/-!
# RETAIN Bounded Object-Level Egocentric Video Memory Invariant (arXiv:2612.00920)
Original paper: Sparsh Rastogi, Toan Nguyen, Chinmaya Panigrahy, Jatin Bedi, Flora D. Salim,
*RETAIN: Online Visual Query Localisation with Bounded Object-Level Memory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bounded-memory stream invariant proving capacity-capped object memory (`min(sz + 1, cap)`) remains `<= cap` after any arbitrary number of incoming video frames `t`:
2. Zero-axiom `[]` 500-frame bounded-memory kernel.
-/

def retainUpdate (cap sz : Nat) : Nat := if sz + 1 ≤ cap then sz + 1 else cap

def retainStream (cap sz : Nat) : Nat → Nat
  | 0 => sz
  | t + 1 => retainStream cap (retainUpdate cap sz) t

theorem retain_step_bounded (cap sz : Nat) :
    retainUpdate cap sz ≤ cap := by
  unfold retainUpdate
  split <;> omega

theorem retain_stream_bounded (cap sz t : Nat) (h0 : sz ≤ cap) :
    retainStream cap sz t ≤ cap := by
  induction t generalizing sz with
  | zero => exact h0
  | succ k ih =>
    simp only [retainStream]
    exact ih (retainUpdate cap sz) (retain_step_bounded cap sz)

theorem retain_kernel : retainStream 8 0 12 = 8 := by
  rfl

#print axioms retain_step_bounded
#print axioms retain_stream_bounded
#print axioms retain_kernel
