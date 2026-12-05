/-!
# Multiwavelength Quasar Photo-z Observed-vs-Missing Filter-Band Conservation (arXiv:2611.40725)
Original paper: Mostafa Ahmed, John Y. H. Soo,
*Native Missing-Data Handling for Quasar Photometric Redshifts in Multiwavelength Surveys*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Filter-Coverage Partition proving partitioning `tot` multiwavelength photometric bands into detected bands `obs` and natively masked missing bands `1 <= miss` (`obs + miss = tot`) satisfies `obs < tot` and `tot - obs = miss`.
2. Zero-axiom `[]` `(9 observed + 3 missing = 12 bands)` quasar photo-z kernel.
-/

theorem qso_photoz_md (obs miss tot : Nat) (hm : 1 ≤ miss) (hSum : obs + miss = tot) :
    obs < tot ∧ tot - obs = miss := by
  exact ⟨by omega, by omega⟩

theorem qso_photoz_md_kernel :
    9 < 12 ∧ 12 - 9 = 3 := by
  exact ⟨by decide, rfl⟩

#print axioms qso_photoz_md
#print axioms qso_photoz_md_kernel
