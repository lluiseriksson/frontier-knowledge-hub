# ZKPoSP: Post-Quantum Zero-Knowledge Proofs for HD Wallets (iacr:2026/1508, Botta et al.): Constructive Lean 4.36.0 Circuit Split

- **Original Source:** Vincenzo Botta, Michal Pospieszalski, Emanuele Ragnoli et al., [iacr:2026/1508](https://eprint.iacr.org/2026/1508)
- **Date (UTC):** 2026-12-05T19:17:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8beaf798d54d4784`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_zkposp_pq_hd_wallet.py`](src/verify_zkposp_pq_hd_wallet.py), [`lean/ZkpospPqHdWallet.lean`](lean/ZkpospPqHdWallet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Vincenzo Botta, Michal Pospieszalski, Emanuele Ragnoli et al. ([iacr:2026/1508](https://eprint.iacr.org/2026/1508), *ZKPoSP: Post-Quantum Zero-Knowledge Proofs for Hierarchical Deterministic Wallets*) prove BIP-32/lattice key derivations in ZK.

## Our Verified Contribution

1. **Universal Seed-Derivation ZK Circuit Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q HD Wallet Constraint Conservation Audit (Python `0/0/0`, `8beaf798d54d4784`):** exact-Q/integer verification.
