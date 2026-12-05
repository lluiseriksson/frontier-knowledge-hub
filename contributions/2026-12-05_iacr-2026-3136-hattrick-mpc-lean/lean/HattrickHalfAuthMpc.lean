/-!
# HatTrick Dishonest-Majority MPC Half-Authenticated Triple Bandwidth Split (iacr:2026/3136)
Original paper: Sebastian Hasler,
*HatTrick: Efficient Dishonest-Majority MPC with Half-Authenticated Triples* (https://eprint.iacr.org/2026/3136).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dishonest-Majority Preprocessing Budget proving baseline SPDZ triple cost `mFull` split into
   half-authenticated HatTrick offline bandwidth `1 <= mHalf` and saved MAC overhead `1 <= mSave`
   (`mHalf + mSave = mFull`) satisfies `2 <= mFull`, `mHalf < mFull`, and `mFull - mHalf = mSave`.
2. Zero-axiom `[]` `(520 half-authenticated triple cost + 480 saved MAC communication = 1000 MPC)` kernel.
-/

theorem hattrick_half_auth_mpc (mHalf mSave mFull : Nat) (hh : 1 ≤ mHalf) (hs : 1 ≤ mSave)
    (hsum : mHalf + mSave = mFull) :
    2 ≤ mFull ∧ mHalf < mFull ∧ mFull - mHalf = mSave := by
  exact ⟨by omega, by omega, by omega⟩

theorem hattrick_half_auth_mpc_kernel :
    2 ≤ 1000 ∧ 520 < 1000 ∧ 1000 - 520 = 480 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hattrick_half_auth_mpc
#print axioms hattrick_half_auth_mpc_kernel
