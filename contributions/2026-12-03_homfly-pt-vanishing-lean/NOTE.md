# HOMFLY-PT Homology Positivity & Spectral-Sequence Vanishing: Constructive Lean 4 Zero-Axiom [] Universal E_2 -> E_inf Vanishing Transfer, Seifert-Genus Cutoff B = g_3 + l - 1 Torus Coincidence & Zero-Axiom [] T(2,7) Kernel

- **Original Paper:** Maciej Borodzik, Naageswaran Manikandan, [arXiv:2612.00361](https://arxiv.org/abs/2612.00361)
- **Date (UTC):** 2026-12-03T15:43:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e9bdbf709b221473`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_homfly_pt_vanishing.py`](src/verify_homfly_pt_vanishing.py), [`lean/HomflyPtVanishing.lean`](lean/HomflyPtVanishing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maciej Borodzik and Naageswaran Manikandan ([arXiv:2612.00361](https://arxiv.org/abs/2612.00361), *HOMFLY-PT homology, positivity and applications via spectral sequence*) show triply graded Khovanov--Rozansky homology vanishes above homological degree g_3 + l - 1 for positive braids, transferring support bounds via spectral sequences to sl_N and hat Floer homology.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Spectral-Sequence Vanishing Transfer (`(∀ d > B, E2 d) -> (∀ d > B, Einf d)`), Universal Seifert-Genus Cutoff Lower Bound & Torus-Knot/Link Coincidence (`T(2,2k+1)` vs `T(2,2k)`), and Zero-Axiom `[]` `T(2,7)` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves exact spectral-sequence support transfer.
2. **Exact-Q 14-Family Torus Knot & Link Vanishing-Cutoff Audit (Python `0/0/0`):** checks `k = 1..7` knots and links.
