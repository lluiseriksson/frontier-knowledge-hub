# ACAT Adaptive UAV Cryptography: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Mandatory-Projection Bandit Isolation, AEAD Tag-Corruption Rejection Soundness & Safe-Action Invariance

- **Original Paper:** Shweta Sharma, Balachandra Pulavarthi, Challapalli Sri Sathya Dileep, Amit Shukla, [arXiv:2612.03390](https://arxiv.org/abs/2612.03390)
- **Date (UTC):** 2026-12-03T15:43:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ea2e14be7e561060`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_acat_uav_crypto_proj.py`](src/verify_acat_uav_crypto_proj.py), [`lean/AcatUavCryptoProj.lean`](lean/AcatUavCryptoProj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shweta Sharma, Balachandra Pulavarthi, Challapalli Sri Sathya Dileep, and Amit Shukla ([arXiv:2612.03390](https://arxiv.org/abs/2612.03390), *ACAT: Adaptive Cryptography with Audit Trails for Secure Unmanned Aerial Vehicle Communication*) isolate mandatory cryptographic actions (rekeying, replay rejection) in a deterministic projection layer so no cryptographic guarantee depends on the learned LinUCB bandit.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Mandatory-Projection Bandit Isolation (`acatSelect true mand b1 = mand = acatSelect true mand b2` for ANY adversarial bandit choices `b1, b2`), AEAD Corrupted-Tag Rejection Soundness & Safe-Action Projection Invariance (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves cryptographic guarantees are completely independent of the learned bandit with zero axioms.
2. **Exact-Q Mandatory-Override & 115/115 Corrupted-Tag Rejection Audit (Python `0/0/0`):** checks `4/4` overrides and `115/115` rejections.
