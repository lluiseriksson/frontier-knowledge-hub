# arXiv:2612.05927 — Subexponential-Time Algorithms for $k$-Set Cover and Hamiltonicity via Containers

- **Paper:** *Subexponential-Time Algorithms for $k$-Set Cover and Hamiltonicity via Containers* (`arXiv:2612.05927`, `cs.DS`, Tomohiro Koana, Soh Kumabe, and Jesper Nederlof — refutes the Set Cover Conjecture of Cygan et al.)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #354
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float executable Container + $\mathbb{F}_2$ rank + Set Cover IE oracle + Hamiltonicity linkage + Boolean tensor CSP verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Matchings Connectivity Matrix $H_{X,Y}$ (`Theorem 2.3`):**
   - Constructed exact matchings connectivity matrices $H_{X,Y}$ over $\mathbb{F}_2$ for $|X|=|Y| \in \{1, 2, 3, 4\}$ (`1!, 2!, 3!, 4!` rows/columns) and verified $\operatorname{rank}_{\mathbb{F}_2}(H_{X,Y}) \le 2^{|X|-1}$ for every $|X|$.

2. **Algorithm 1 Container Lemma & $k$-Set Cover Pipeline (`Lemma 3.1`, `Lemma 4.1`, `Claims 4.2–4.4`):**
   - Implemented executable `Algorithm 1` (`build_containers`) and verified fingerprint idempotence $f(f(S)) = f(S)$, container bounds $|f(S)| < \ell$, $|C| < 2\ell d$, $|\mathcal{C}| < d^\ell$, and complete downward-closed coverage $S \subseteq g(f(S))$ on concrete canonical cover systems.
   - Verified `Claim 4.2` downward closure via $w(S) = \sum_{i \in S} (2^m - 2^{m-i})$, inclusion-exclusion membership oracle `Claim 4.4`, `Eq. (3)` bound with zero-float $2e < 6$, and exact recovery $\operatorname{scov}(\mathcal{F}) = \min_i \operatorname{scov}(\mathcal{F}_i)$.

3. **Hamiltonicity Linkages, Dyadic Hierarchy & Tensor Contraction Reduction (`Lemma 5.1`, `Claims 5.2–5.3`, `Appendix A`):**
   - Verified `Claim 5.2` downward closure and `Claim 5.3` rank-based bound ($|\mathcal{S}_j| \le \binom{n}{j}^2 2^j$) across all canonical linkages of $K_4$, dyadic tour triple splitting on $n = 2^3 + 1 = 9$, log-binomial superadditivity across 210 grid pairs, and exact Boolean tensor network contraction $Z = \#\text{SAT} < 2^{N+1}$ on the variable-occurrence subdivision gadget of `Theorem A.1`.

## Artifacts
- Zero-float Python verifier: [`verify_containers_setcover_ham.py`](verify_containers_setcover_ham.py)
- Deterministic JSON certificate: [`cert_containers_setcover_ham.json`](cert_containers_setcover_ham.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`ContainersSetcoverHam.lean`](ContainersSetcoverHam.lean)
