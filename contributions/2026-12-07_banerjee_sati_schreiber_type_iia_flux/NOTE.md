# Flux Quantization of Type IIA in Unstable K-Theory (arXiv:2605.25035)

- **Authors:** Pinak Banerjee, Hisham Sati, Urs Schreiber (`hep-th`, `math.AT`)
- **Pure-stdlib zero-float verifier:** [verify_banerjee_sati_schreiber_type_iia_flux.py](verify_banerjee_sati_schreiber_type_iia_flux.py) — `361/361` exact-Q checks pass (`CERT_SHA256=5a8fe5d5b684f97a450f707f6c96eef5a2a98d498c4322f99be7659187be398c`).
  - Verifies unstable Blakers-Massey connectivity (`bmConn(3,7) = 9` for $\mathbb{H}P^2$), 7-equivalence comparisons (`ComparisonMapIs7Equivalence`, `ComparisonOfFibrationsIs7Equivalence`) across homotopy groups of $S^4$, $BSU(2)$, and $B\widehat{SU(2)}$ up to degree $7$, torsion homomorphism vanishing $\mathrm{Hom}(\mathbb{Z}/12, \mathbb{Z}) = 0$, and rational Pontryagin/flux-quantization Bianchi identities.
- **Lean 4.36.0 kernel:** [BanerjeeSatiSchreiberTypeIiaFlux.lean](lean/BanerjeeSatiSchreiberTypeIiaFlux.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
