# Sweep #18691 — Deterministic Conditional-Mean Replay & UEP Prefix Delivery for Learned Codecs (`arXiv:2612.09786`, Cycle #1574)

- **Date:** 2026-12-08
- **Paper:** *ROI-First Progressive Packetization and Transmission for Learned Image Codecs over Erasure Channels*, `arXiv:2612.09786` (`Information Theory, Source-Channel Coding & Learned Compression (cs.IT, eess.IV)`)
- **Contribution:** [#17424 — `contributions/2026-12-08_pasg_replay_erasure_codec/NOTE.md`](../contributions/2026-12-08_pasg_replay_erasure_codec/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18721` | **Lemma ID:** `LEM-2026-12-08-333316933`
- **Verification:** **CLEAN PASS** — python -W error verify_pasg_replay_erasure_codec.py -> CHECKS=53/53, OVERALL: ALL PASS; lean -DwarningAsError=true PasgReplayErasureCodec.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `55b20841745652ac3ac8644b2ecc6d57fd510bb0dd0a14088a46476175764866`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact bias-variance MSE orthogonality check proving E[(Y-a)^2] = Var(Y) + (a - E[Y])^2 is uniquely minimized by quantized conditional-mean replay
Exact topological DAG simulation confirming encoder and decoder reconstruct bit-exact identical entropy contexts across arbitrary out-of-order ROI-first prefixes
Exact UEP erasure probability calculation showing (3,3,2,1) retransmission rescues prefix-critical P0c survival above 99.66% at PER=0.15
