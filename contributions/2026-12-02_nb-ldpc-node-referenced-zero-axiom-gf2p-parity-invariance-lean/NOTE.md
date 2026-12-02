# Node-Referenced Column-Layered NB-LDPC Decoder: Zero-Axiom GF(2^p) Parity-Sum Invariance & Re-Centering Proofs in Lean 4 + GF(16)/GF(64) Bit-Exact Audit

- **Original Paper:** Bozhi Wang & Min Lin, [arXiv:2612.01995](https://arxiv.org/abs/2612.01995)
- **Date (UTC):** 2026-12-02T23:17:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`552ac2c724c397f6`), Lean 4.36.0 `6/6` (`5/6` ZERO-AXIOM `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_nb_ldpc_node_referenced.py`](src/verify_nb_ldpc_node_referenced.py), [`lean/NBLDPCNodeReferenced.lean`](lean/NBLDPCNodeReferenced.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bozhi Wang and Min Lin ([arXiv:2612.01995](https://arxiv.org/abs/2612.01995), *A Node-Referenced Column-Layered Non-Binary LDPC Decoder Without Per-Edge Origins*) eliminate per-edge origin storage `o_{m,v}` in column-layered TMM NB-LDPC decoders over `GF(2^p)` by re-referencing check-node differences against each variable node's single hard decision, preserving exact check-node parity sums `beta_m`.

## Our Verified Contribution

1. **Zero-Axiom `GF(2^p)` Column-Layered Parity & Re-Centering Proofs (Lean 4):** Proves ALL FIVE structural theorems with ZERO axioms (`[]`!): `GF(2^p)` XOR commutativity, associativity, self-cancellation, exact incremental column-layered update invariance `(sOther + oOld) + (oOld + oNew) = sOther + oNew` and extrinsic recovery `betaNew + oNew = sOther` (without per-edge origins!), and exact deviation re-centering involution, plus a GF(16) multi-step column-layered kernel certificate.
2. **Bit-Exact `GF(16)` & `GF(64)` Column-Layered Decoder Audit (Python `0/0/0`):** Constructs `GF(16)` and `GF(64)` from first principles and runs `10` full column-layered sweeps (`160` variable-node updates) on a `4x8` regular (`d_v = 2, d_c = 4`) NB-LDPC code, confirming 100% bit-exact agreement on every check syndrome and extrinsic message between per-edge-origin and node-referenced decoders while saving `(E - N)*p` bits.
