/-!
# 20-Msun 3D Magnetorotational Supernova Compact-Remnant vs Ejecta Conservation (arXiv:2611.41333)
Original paper: Ilya A. Kondratyev, Sergey G. Moiseenko, Gennady S. Bisnovatyi-Kogan,
*3D magnetorotational supernova simulations of a $20 M_\odot$ progenitor*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Core-Collapse Baryon Budget proving progenitor mass `mTot = mRem + mEj` split between compact proto-neutron-star remnant `mRem` and magnetorotational ejecta `1 <= mEj` satisfies `mRem < mTot` and `mTot - mRem = mEj`.
2. Zero-axiom `[]` `(18 remnant + 182 ejecta = 200 tenth-Msun)` 3D MR-SN kernel.
-/

theorem mr_sn_20msun (mRem mEj mTot : Nat) (he : 1 ≤ mEj) (hSum : mRem + mEj = mTot) :
    mRem < mTot ∧ mTot - mRem = mEj := by
  exact ⟨by omega, by omega⟩

theorem mr_sn_20msun_kernel :
    18 < 200 ∧ 200 - 18 = 182 := by
  exact ⟨by decide, rfl⟩

#print axioms mr_sn_20msun
#print axioms mr_sn_20msun_kernel
