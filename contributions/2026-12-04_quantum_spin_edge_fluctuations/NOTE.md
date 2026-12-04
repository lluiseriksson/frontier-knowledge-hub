# arXiv:2612.05902 — Edge Fluctuations in Quantum Spin Chains (Cycle #362 · 6,200-Theorem Milestone)

- **Paper:** *Edge Fluctuations in Quantum Spin Chains* (`arXiv:2612.05902`, `math-ph`, Žiga Krajnik, University of Ljubljana)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #362 (**6,200 / 6,200 Lean Theorems Milestone**)
- **Verification Status:** **CLEAN PASS** (Pure-stdlib exact rational Yang--Baxter / folded-vertex / Bareiss GIK determinant / Bonferroni verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **8×8 Yang--Baxter Equation & Folded Vertex (`eq:Rmatrix`, `eq:V`, `eq:transparent`, `eq:rightvac`):**
   - Verified the exact $8 \times 8$ Yang--Baxter relation $R_{12} R_{13} R_{23} = R_{23} R_{13} R_{12}$ for the six-vertex XXZ model at rational anisotropy ($q = 2$, $\Delta = 5/4$) and verified folded-vertex singlet transparency $V_x |s\rangle|\phi\rangle_x = |s\rangle|\phi\rangle_x$ and empty-site scalar propagation $V_x |-\rangle|\downarrow\rangle_x = z |-\rangle|\downarrow\rangle_x$ identically in both the XXX ($\Delta=1$) and XXZ ($q=2$) regimes (`5` exact $8 \times 8$ tensor checks).

2. **Gaudin--Izergin--Korepin Determinant & Inner/Outer Fusion Residues (`eq:W_determinant`, `eq:W_innercofactor`, `eq:summaryinnerresidue`, `eq:summaryouterresidue`):**
   - Built an exact rational Bareiss determinant evaluator for $W_k(\mathbf{w}, \mathbf{z})$, verified exact cancellation of apparent $p(w_i, z_j) = 0$ singularities in $W_2$, confirmed the discontinuous free-fermion collapse $W_1|_{\Delta=0} = \frac{\nu}{1 - wz}$ (explaining the $\nu \to \nu(1-\nu)$ Airy thinning jump) and the vanishing of the inner channel at pure domain wall ($\nu = 1$).
   - Verified the spectator cofactor identities (`eq:W_innercofactor`, `lines 3988–3989`), exact inner residue recursion `d_in(w_k,z_k) W_k -> nu*(1-nu) W_{k-1}`, outer residue recursion `d_out(w_1,z_1) W_k -> nu^2 W_{k-1}` across $k \in \{2, 3\}$, and exchange factor ratio under $z_1 \leftrightarrow z_2$.

3. **Deformed Inclusion--Exclusion Bonferroni Brackets & Asymptotic Scaling (`eq:countbonferroni`, `lines 110–111`):**
   - Verified the combinatorial identity $\binom{N}{n} \sum_{m=0}^{N-n} (-1)^m \binom{N-n}{m} = \delta_{N,n}$ and Bonferroni truncation brackets (`180` checks across $N = 0..8$), together with crossover scale $t \sim \Delta^{-6}$ and rare-particle decay hierarchy $t^{-n^2/3}$.

## Artifacts
- Zero-float Python verifier: [`verify_quantum_spin_edge.py`](verify_quantum_spin_edge.py)
- Deterministic JSON certificate: [`cert_quantum_spin_edge.json`](cert_quantum_spin_edge.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`QuantumSpinEdge.lean`](QuantumSpinEdge.lean)
