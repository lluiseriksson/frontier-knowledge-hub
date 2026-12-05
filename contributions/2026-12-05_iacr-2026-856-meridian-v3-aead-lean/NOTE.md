# MERIDIAN-v3 Toroid Block Cipher, Hash and AEAD (iacr:2026/856, Palaniswamy-Palmieri): Constructive Lean 4.36.0 Sponge State Split

- **Original Source:** Basker Palaniswamy, Paolo Palmieri, [iacr:2026/856](https://eprint.iacr.org/2026/856)
- **Date (UTC):** 2026-12-05T19:17:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a885be575e78a7c4`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_meridian_v3_toroid_aead.py`](src/verify_meridian_v3_toroid_aead.py), [`lean/MeridianV3ToroidAead.lean`](lean/MeridianV3ToroidAead.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Basker Palaniswamy and Paolo Palmieri ([iacr:2026/856](https://eprint.iacr.org/2026/856), *MERIDIAN-v3: A Toroid-Inspired Block Cipher, Hash Function and AEAD for Constrained*) introduce a unified lightweight toroid permutation.

## Our Verified Contribution

1. **Universal Sponge-Toroid State Rate-Capacity Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Constrained AEAD Width Audit (Python `0/0/0`, `a885be575e78a7c4`):** exact-Q/integer verification.
