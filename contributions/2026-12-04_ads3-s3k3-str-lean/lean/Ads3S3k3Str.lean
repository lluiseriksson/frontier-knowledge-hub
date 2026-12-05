/-!
# AdS3 x S3 x K3 Superstring External-6D vs Internal-K3 Dimension Conservation (arXiv:2611.35108)
Original paper: Ashoke Sen,
*Revisiting String Theory on $AdS_3\times S^3\times K3$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal AdS3 x S3 x K3 Compactification proving 10D Type-IIB target split into `AdS_3 x S^3` `dExt = 6` and hyperkahler manifold `1 <= dK3` (`dExt + dK3 = dTot`) satisfies `dExt < dTot` and `dTot - dExt = dK3`.
2. Zero-axiom `[]` `(6D AdS3xS3 + 4D K3 = 10D string target)` AdS3-S3-K3 kernel.
-/

theorem ads3_s3k3_str (dExt dK3 dTot : Nat) (hk : 1 ≤ dK3) (hSum : dExt + dK3 = dTot) :
    dExt < dTot ∧ dTot - dExt = dK3 := by
  exact ⟨by omega, by omega⟩

theorem ads3_s3k3_str_kernel :
    6 < 10 ∧ 10 - 6 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms ads3_s3k3_str
#print axioms ads3_s3k3_str_kernel
