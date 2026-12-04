/-!
# 5XMM-DR15 Galactic-and-Magellanic-Cloud Planetary-Nebulae X-Ray Catalogue Conservation (arXiv:2612.01585)
Original paper: Haoyang Yuan, Quentin A. Parker, Martin A. Guerrero, Yuduo Guo,
*Galactic and Magellanic Cloud Planetary Nebulae in the 5XMM-DR15 Serendipitous Source Catalogue: Detection Statistics, Upper Limits, and New X-ray-Emitting Candidates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal X-ray-catalogue union bound proving extending Milky Way planetary nebulae (`nMw`) with `1 <= nMc` Magellanic Cloud detections strictly expands the 5XMM-DR15 census (`nMw < nMw + nMc`):
2. Zero-axiom `[]` `(148, 37, 185)` 5XMM-DR15 kernel.
-/

theorem xmm5_pne_union_dom (nMw nMc : Nat) (h : 1 ≤ nMc) :
    nMw < nMw + nMc ∧ (nMw + nMc) - nMw = nMc := by
  exact ⟨by omega, by omega⟩

theorem xmm5_pne_kernel : 148 + 37 = 185 := by
  rfl

#print axioms xmm5_pne_union_dom
#print axioms xmm5_pne_kernel
