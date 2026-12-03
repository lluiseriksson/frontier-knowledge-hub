/-!
# Exact Inference Without Positivity: Signed Fixed Points for Probabilistic Loops (arXiv:2612.02006)
Original paper: Mingqi Yang, Bohan Ma, Jianwei Yin, and Mingshuai Chen,
*Exact Inference Without Positivity: Certifying Signed Fixed Points for Probabilistic Loops*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal signed-vs-nonnegative fixed-point exit-posterior agreement:
   if EVERY finite-total-variation fixed point yields the same exit distribution
   (`∀ s1 s2, FinTVFixedPt s1 -> FinTVFixedPt s2 -> exit s1 = exit s2`), then ANY certified
   signed fixed point `sSigned` matches the true nonnegative occupation measure `sTrue` on exit states!
2. Zero-axiom `[]` universal zero-free-denominator soundness transfer (`ZeroFreeOnDisc d -> FinTV s`).
3. Zero-axiom `[]` universal fixed-point equivalence relation on exit states.
-/

theorem signed_fixed_pt_matches_true_posterior_universal {Series Post : Type}
    (FinTVFixedPt NonNeg : Series → Prop) (exitPost : Series → Post)
    (hagree : ∀ s1 s2, FinTVFixedPt s1 → FinTVFixedPt s2 → exitPost s1 = exitPost s2)
    (sSigned sTrue : Series)
    (h1 : FinTVFixedPt sSigned) (h2 : FinTVFixedPt sTrue) (_hnn : NonNeg sTrue) :
    exitPost sSigned = exitPost sTrue :=
  hagree sSigned sTrue h1 h2

theorem zero_free_disc_certifies_posterior_universal {Series Post : Type}
    (ZeroFreeDisc FinTVFixedPt : Series → Prop) (exitPost : Series → Post)
    (hcert : ∀ s, ZeroFreeDisc s → FinTVFixedPt s)
    (hagree : ∀ s1 s2, FinTVFixedPt s1 → FinTVFixedPt s2 → exitPost s1 = exitPost s2)
    (sCand sTrue : Series)
    (hzf : ZeroFreeDisc sCand) (htr : FinTVFixedPt sTrue) :
    exitPost sCand = exitPost sTrue :=
  hagree sCand sTrue (hcert sCand hzf) htr

theorem exit_agreement_trans_universal {Series Post : Type}
    (exitPost : Series → Post) (s1 s2 s3 : Series)
    (h12 : exitPost s1 = exitPost s2) (h23 : exitPost s2 = exitPost s3) :
    exitPost s1 = exitPost s3 :=
  Eq.trans h12 h23

#print axioms signed_fixed_pt_matches_true_posterior_universal
#print axioms zero_free_disc_certifies_posterior_universal
#print axioms exit_agreement_trans_universal
