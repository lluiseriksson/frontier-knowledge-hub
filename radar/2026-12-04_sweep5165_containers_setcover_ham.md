# Sweep #5165 — Subexponential k-Set Cover & Hamiltonicity via Containers (Set Cover Conjecture Refutation) (`arXiv:2612.05927`, Cycle #354)

- **Date:** 2026-12-04
- **Paper:** *Subexponential-Time Algorithms for k-Set Cover and Hamiltonicity via Containers*, `arXiv:2612.05927` (`cs.DS`)
- **Contribution:** [#5019 — `contributions/2026-12-04_containers_setcover_ham/NOTE.md`](../contributions/2026-12-04_containers_setcover_ham/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5190` | **Lemma ID:** `LEM-2026-12-04-333315714`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float executable Algorithm 1 Container verifier + F2 matchings rank H_{X,Y} + Set Cover IE oracle + K4 linkage/dyadic/Boolean tensor CSP checks (SHA-256 `90bc9d2dff03c20472e3a1eacd54bdb797853b1c352bd10f07ce749f99176d64`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- **Matchings Connectivity Matrix $H_{X,Y}$ (`Theorem 2.3`)**: Verified exact $\mathbb{F}_2$ rank $\operatorname{rank}_{\mathbb{F}_2}(H_{X,Y}) \le 2^{|X|-1}$ for $|X|=1..4$, attaining exact equality $(1, 2, 4, 8)$.
- **Container Lemma & Set Cover Pipeline (`Lemma 3.1`, `Lemma 4.1`, `Claims 4.2–4.4`)**: Verified Algorithm 1 fingerprint idempotence $f(f(S))=f(S)$, container bounds, downward closure via $w(S)=\sum_{i\in S}(2^m-2^{m-i})$, 299 inclusion-exclusion oracle queries, `Eq. (3)` with $2e<6$, and exact $\operatorname{scov}(\mathcal{F}) = \min_i \operatorname{scov}(\mathcal{F}_i)=2$.
- **Hamiltonicity Linkages, Dyadic Hierarchy & Tensor CSP (`Lemma 5.1`, `Claims 5.2–5.3`, `Theorem A.1`)**: Verified downward closure and $\binom{n}{j}^2 2^j$ bounds over 61 canonical $K_4$ linkages, dyadic tour splitting on $n=9$, 729 log-binomial superadditivity pairs, and exact Boolean tensor network contraction $Z=\#\text{SAT}=2$ on the bipartite subdivision gadget.
