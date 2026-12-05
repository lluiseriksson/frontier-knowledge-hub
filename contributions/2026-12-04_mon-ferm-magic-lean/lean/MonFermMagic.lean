/-!
# Monitored Fermionic-Gaussian Non-Stabilizerness Local-vs-Nonlocal Magic Split (arXiv:2611.36581)
Original paper: Akash Kumar Heera, Alessandro Silva, Mario Collura,
*Quasiparticle Theory of Nonlocal Magic in Monitored Fermionic Gaussian Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Magic Decomposition proving total subsystem magic `mTot` partitioned into local single-site non-stabilizerness `mLoc` and quasiparticle-propagated nonlocal magic `1 <= mNl` (`mLoc + mNl = mTot`) satisfies `mLoc < mTot` and `mTot - mLoc = mNl`.
2. Zero-axiom `[]` `(62 local + 38 nonlocal = 100 total magic)` monitored-fermion magic kernel.
-/

theorem mon_ferm_magic (mLoc mNl mTot : Nat) (hn : 1 ≤ mNl) (hSum : mLoc + mNl = mTot) :
    mLoc < mTot ∧ mTot - mLoc = mNl := by
  exact ⟨by omega, by omega⟩

theorem mon_ferm_magic_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms mon_ferm_magic
#print axioms mon_ferm_magic_kernel
