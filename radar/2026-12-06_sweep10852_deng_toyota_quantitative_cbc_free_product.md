# Sweep #10852 — Quantitative Coarse Baum-Connes Permanence for Free Products X * Y Without Subspace Permanence (`arXiv:2604.15154`, Cycle #855)

- **Date:** 2026-12-06
- **Paper:** *The quantitative coarse Baum-Connes conjecture for free products*, `arXiv:2604.15154` (`Coarse Geometry, Quantitative K-Theory & Baum-Connes for Free Products`)
- **Contribution:** [#10303 — `contributions/2026-12-06_deng_toyota_quantitative_cbc_free_product/NOTE.md`](../contributions/2026-12-06_deng_toyota_quantitative_cbc_free_product/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10882` | **Lemma ID:** `LEM-2026-12-06-333316214`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_deng_toyota_quantitative_cbc_free_product.py`, `-W error`, 1869 exact Bass-Serre-metric/r-decomposition/Roe-propagation checks, sha256 `937211eaa22190ab31beda5a48ce2536cbfc3a04287abd95943eab5a1b26dfc8`) + Lean 4.36.0 (`DengToyotaQuantitativeCbcFreeProduct.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `937211eaa22190ab31beda5a48ce2536cbfc3a04287abd95943eab5a1b26dfc8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Free product permanence (Main Theorem): quantitative coarse Baum-Connes passes from X and Y to their metric free product X * Y.
- Bass-Serre infinite-valence avoidance (Lemmas subtree, tree setminus tree): controlled r-decompositions over the Bass-Serre tree via quantitative Mayer-Vietoris.
- Non-embeddable applications: settles quantitative CBC for G * X when G is an Arzhantseva-Tessera extension lacking coarse Hilbert embedding.
