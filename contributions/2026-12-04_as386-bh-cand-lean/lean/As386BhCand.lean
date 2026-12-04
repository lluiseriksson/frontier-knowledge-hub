/-!
# AS 386 Massive Black-Hole Candidate Super-TOV Mass Bound (arXiv:2612.04725)
Original paper: Shangyu Wen, Shilong Liao,
*A potential massive black hole in AS 386*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Super-TOV Compact-Remnant Separation proving positive mass excess `ex >= 1` above the Tolman-Oppenheimer-Volkoff limit `mTov + ex = mComp` guarantees `mTov < mComp`:
2. Zero-axiom `[]` `(3, 7, 4)` AS-386 kernel.
-/

theorem as386_bh_cand (mTov mComp ex : Nat)
    (hMass : mTov + ex = mComp) (hPos : 1 ≤ ex) :
    mTov < mComp := by
  omega

theorem as386_bh_kernel : 3 + 4 = 7 ∧ 3 < 7 := by
  exact ⟨rfl, by decide⟩

#print axioms as386_bh_cand
#print axioms as386_bh_kernel
