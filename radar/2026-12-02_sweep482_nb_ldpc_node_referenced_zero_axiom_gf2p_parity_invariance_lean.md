# Sweep #482 — Node-Referenced Column-Layered NB-LDPC Decoder: Zero-Axiom GF(2^p) Parity-Sum Invariance & Re-Centering Proofs in Lean 4 + GF(16)/GF(64) Bit-Exact Audit (`arXiv:2612.01995`)

- **Date (UTC):** 2026-12-02T23:17:34Z
- **Original author(s):** Bozhi Wang & Min Lin ([arXiv:2612.01995](https://arxiv.org/abs/2612.01995))
- **Contribution:** `contributions/2026-12-02_nb-ldpc-node-referenced-zero-axiom-gf2p-parity-invariance-lean` (#465)
- **Verification:** Python `0/0/0` (`552ac2c724c397f6`), Lean 4.36.0 `6/6` (`5/6` ZERO-AXIOM `[]`, `0 Classical.choice`)
- **Key verified results:**
  - **Zero-Axiom (`5/6` `[]`!) `GF(2^p)` Column-Layered Parity & Re-Centering Proofs (Lean 4 `6/6`, `0 Classical.choice`):** proves `GF(2^p)` XOR group laws, exact incremental check-node update invariance & extrinsic recovery without per-edge origins, deviation re-centering involution, and a GF(16) multi-update cert.
  - **Bit-Exact `GF(16)` & `GF(64)` Decoder Equivalence Audit (`0/0/0`):** runs `160` column-layered variable-node updates across `GF(16)` and `GF(64)`, verifying 100% bit-exact parity/extrinsic match with zero per-edge origin storage (`32` & `48` bits saved on `4x8` regular code).
