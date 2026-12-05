# Sweep #10316 — L-Packet Multiplicity & Integral Splitting Obstruction in K_0(C_r* G) (`arXiv:2608.02461`, Cycle #764)

- **Date:** 2026-12-05
- **Paper:** *L-packet multiplicity and integral structure in the K-theory of real inner forms*, `arXiv:2608.02461` (`Operator Algebras, Discrete Series K-Theory & Shelstad Character Identity`)
- **Contribution:** [#9854 — `contributions/2026-12-05_l_packet_integral_splitting/NOTE.md`](../contributions/2026-12-05_l_packet_integral_splitting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10346` | **Lemma ID:** `LEM-2026-12-05-333316123`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_l_packet_integral_splitting.py`, `-W error`, 305 exact Weyl-index/rational-projector/Sp(p,q)-binomial checks, sha256 `f58f0f00b8c98b174bb5920a880d9e8cdee39483b98bfa7c1c7336b8238a199b`) + Lean 4.36.0 (`LPacketIntegralSplitting.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `f58f0f00b8c98b174bb5920a880d9e8cdee39483b98bfa7c1c7336b8238a199b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Integral transfer composition (`Dai-Chao`): proves C_G o J_G = [W_G : W_K] id_{R(G_c)} combining elliptic orbital traces with L-packet maps.
- Splitting obstruction sequence: identifies K_0(C_r* G) / (im J_G (+) ker C_G) explicitly as [W_G : W_K]-torsion.
- Odd prime obstructions: SL(2,R) yields 2-torsion defect while Sp(p,q) yields binom(p+q,p), introducing all odd primes.
