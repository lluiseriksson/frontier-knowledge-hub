# arXiv:2612.04952 — The Corrected BMV Conjecture and Centrality in Finite von Neumann Algebras (Cycle #364)

- **Paper:** *The Corrected BMV Conjecture and Centrality in Finite von Neumann Algebras* (`arXiv:2612.04952`, `math.FA`, Trung Hoa Dinh, Minh Toan Ho, and Cong Trinh Le)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #364 (`6,240 / 6,240` cumulative Lean theorems)
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float finite von Neumann algebra & word-trace verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Spectral Pinching, Cyclic Word Traces, & Corrected BMV Hierarchy (`Theorem \ref{thm:main}`, `Corollary \ref{cor:bound}`, `eq:orthog`, `eq:radial`):**
   - Verified on concrete rational $M_3(\QQ)$ positive operators $(A, B)$ with non-trivial $E_A$ pinching (`M_2(Q) (+) Q`) that `eq:orthog` ($\tau(YC)=0$, $\tau(B^2-D^2) = \|B-D\|_{2,\tau}^2 = 1/3$) holds, brute-force word sums $\word_{n,m}(A, B)$ agree identically with the cyclic composition average `eq:cyclic` across `30` `(n, m)` pairs, equality holds for `m in {0, 1}`, and `Corollary \ref{cor:bound}` brackets hold strictly for `m >= 2`.
   - Verified exact Hankel PSD moment matrices `[M_{p_i+p_j, q_i+q_j}]`, `[M_{p_i+p_j+1, q_i+q_j}]`, `[M_{p_i+p_j, q_i+q_j+1}]` via rational $LDL^T$ (`lines 511–515`) and PRT radial total mass $\eta(\R^2) = \frac{1}{12}\|B-D\|_{2,\tau}^2 = \frac{1}{36}$ (`eq:radial`).

2. **Commuting-Square Signed Decomposition & Centrality Localization (`Theorem \ref{thm:signed}`, `Lemma \ref{path}`, `Theorems \ref{main}`, `\ref{classification}`):**
   - Constructed the block finite von Neumann algebra inclusion $\N = (M_2(\QQ)\oplus\QQ)\oplus M_2(\QQ) \subset \M = M_3(\QQ)\oplus M_2(\QQ)$ with nontrivial central complement `1 - z_E` (`lines 630–636`), verifying `EF = FE` and positive total mass / negative bound `eq:general-mass`, `eq:negative`.
   - Verified exact agreement between the brute-force `[t^2]` quartic trace defect $K_{2k}(A - o1; C, V)$ and the Dirichlet 4-simplex formula `4 tau(p V^2) (beta - alpha)^{2k} * 6 / ((2k+1)(2k+2)(2k+3))` (`Lemma \ref{path}`, `eq:pathformula`) across `k = 0..3`, exhibiting direct violation of the quartic localization bound `eq:loc` for noncentral `A` while confirming vanishing for central directions.

## Artifacts
- Zero-float Python verifier: [`verify_corrected_bmv_vna.py`](verify_corrected_bmv_vna.py)
- Deterministic JSON certificate: [`cert_corrected_bmv_vna.json`](cert_corrected_bmv_vna.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`CorrectedBmvVna.lean`](CorrectedBmvVna.lean)
