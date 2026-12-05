/-!
# XRISM Galactic-Center Fe K-Alpha Line-Complex Energy Ordering (arXiv:2612.05006)
Original paper: Anje Yoshimoto, Masayoshi Nobukawa, Katsuji Koyama, Shigeo Yamauchi, Hideki Uchiyama, Kumiko K. Nobukawa, Kaya Mori, Yuma Aoki, Hironori Matsumoto, Yoshitomo Maeda,
*Disentangling the Galactic Center X-ray Emission with XRISM*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fe-Complex Spectral Separation proving neutral Fe I (`6.40 keV`), He-like Fe XXV (`6.70 keV`), and H-like Fe XXVI (`6.97 keV`) centroids `eNeu < eHe < eH` satisfy strict overall span `eNeu < eH` and exact additive separation `(eHe - eNeu) + (eH - eHe) = eH - eNeu`.
2. Zero-axiom `[]` `((6700 - 6400) + (6970 - 6700) = 570 eV)` XRISM Galactic-Center kernel.
-/

theorem xrism_gc_xray (eNeu eHe eH : Nat) (h1 : eNeu < eHe) (h2 : eHe < eH) :
    eNeu < eH ∧ (eHe - eNeu) + (eH - eHe) = eH - eNeu := by
  exact ⟨by omega, by omega⟩

theorem xrism_gc_xray_kernel :
    6400 < 6970 ∧ (6700 - 6400) + (6970 - 6700) = 6970 - 6400 := by
  exact ⟨by decide, rfl⟩

#print axioms xrism_gc_xray
#print axioms xrism_gc_xray_kernel
