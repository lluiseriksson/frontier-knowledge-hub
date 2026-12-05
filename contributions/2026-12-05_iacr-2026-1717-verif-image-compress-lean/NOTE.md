# Verifiable Compression of Images (iacr:2026/1717, Zhang-Zhou-Bunz): Constructive Lean 4.36.0 Pruning Budget Split

- **Original Source:** Yue Zhang, Mingxun Zhou, Benedikt Bunz, [iacr:2026/1717](https://eprint.iacr.org/2026/1717)
- **Date (UTC):** 2026-12-05T19:17:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a0d9175532c83c39`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_verif_image_compress.py`](src/verify_verif_image_compress.py), [`lean/VerifImageCompress.lean`](lean/VerifImageCompress.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Yue Zhang, Mingxun Zhou, and Benedikt Bunz ([iacr:2026/1717](https://eprint.iacr.org/2026/1717), *Verifiable Compression of Images*) verify lossy DCT image compression with ZK proofs over signed pixels.

## Our Verified Contribution

1. **Universal Verifiable-Codec Payload Pruning Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Compressed Media Bandwidth Audit (Python `0/0/0`, `a0d9175532c83c39`):** exact-Q/integer verification.
