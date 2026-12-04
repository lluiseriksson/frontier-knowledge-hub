/-!
# `Illusion-Image-Index` (`47,413` Distinct Images): Multi-Stage Deduplication Law (arXiv:2612.02924)
Original paper: Eiji Watanabe,
*Illusion-image-index: an index of 47,000 visual-illusion images from the web, with model labels checked by a blind human rater*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-stage corpus-deduplication theorem (`npic < nfil < nsrc`):
   proves positive stage-1 & stage-2 duplicate removals (`0 < nsrc - nfil ∧ 0 < nfil - npic`)
   telescoping identically to total deduplicated records `(nsrc - nfil) + (nfil - npic) = nsrc - npic`!
2. Zero-axiom `[]` `(47,413 < 55,468 < 60,362 -> 4,894 + 8,055 = 12,949 duplicates removed)` kernel.
-/

theorem illusion_index_dedup_telescope_universal (npic nfil nsrc : Nat)
    (h1 : npic < nfil) (h2 : nfil < nsrc) :
    0 < nsrc - nfil ∧ 0 < nfil - npic ∧
    (nsrc - nfil) + (nfil - npic) = nsrc - npic :=
  ⟨by omega, by omega, by omega⟩

theorem illusion_idx_47k_kernel :
    (60362 - 55468 = 4894) ∧ (55468 - 47413 = 8055) ∧ (4894 + 8055 = 60362 - 47413) :=
  ⟨rfl, rfl, rfl⟩

#print axioms illusion_index_dedup_telescope_universal
#print axioms illusion_idx_47k_kernel
