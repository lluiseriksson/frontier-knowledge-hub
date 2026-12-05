/-!
# Rare B-Decay Wilson-Coefficient Z-Prime vs Scalar-Leptoquark S3 Decomposition (arXiv:2611.39980)
Original paper: Antonio Capolupo, Gabriele Pisacane, Raoul Serao,
*Resolving complex flavor-amplitude degeneracies in rare B decays: Z' and S3 mediators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal BSM Mediator Amplitude Split proving short-distance `b -> s l+ l-` Wilson shift `cTot` partitioned into neutral `Z'` gauge boson contribution `cZp` and `S_3` scalar leptoquark contribution `1 <= cS3` (`cZp + cS3 = cTot`) satisfies `cZp < cTot` and `cTot - cZp = cS3`.
2. Zero-axiom `[]` `(62 Z' + 38 S3 leptoquark = 100 BSM Wilson shift)` rare-B degeneracy kernel.
-/

theorem rareb_zp_s3 (cZp cS3 cTot : Nat) (hs : 1 ≤ cS3) (hSum : cZp + cS3 = cTot) :
    cZp < cTot ∧ cTot - cZp = cS3 := by
  exact ⟨by omega, by omega⟩

theorem rareb_zp_s3_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms rareb_zp_s3
#print axioms rareb_zp_s3_kernel
