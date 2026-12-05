# Cycle #463 — arXiv:2611.31458 (`A fermionic framework for quantum machine learning benchmarks`)

**Authors:** Jérémie Gince, Ayana Sarkar, Stefanos Kourtis (Université de Sherbrooke / Institut quantique / Mila)
**Source:** [arXiv:2611.31458](https://arxiv.org/abs/2611.31458) (`main.tex`)

## Key Findings & Independent Verification

1. **Exact Matchgate Covariance Propagation & Gaussian Overlap Identities (Sec. 2.1–2.2, Supp. A):**
   - Verified over $3$ rational Cayley $\mathrm{SO}(2n)$ transformation pairs ($n=2, 3$ fermionic modes) that pure covariance propagation $\Gamma = R \Gamma_0 R^T$ preserves skew-symmetry $\Gamma^T = -\Gamma$ and the canonical purity invariant $\Gamma^2 = -I_{2n}$.
   - Verified exact equality between Bravyi's Pfaffian minor expansion and closed-form determinant overlap across all even submatrices:
     $$2^{2n} \operatorname{Tr}(\rho\rho')^2 = \left(\sum_{|S|\text{ even}} \operatorname{Pf}(\Gamma|_S)\operatorname{Pf}(\Gamma'|_S)\right)^2 = \det(I_{2n} - \Gamma\Gamma').$$
   - Confirmed exact order-2 Pfaffian trace reduction $\kappa_2(\bm{x},\bm{x}') = -2^{-(n+1)}\operatorname{Tr}(\Gamma(\bm{x})\Gamma(\bm{x}'))$, pure-state sector diagonal norm $\kappa_{2p}(\bm{x},\bm{x}) = 2^{-n}\binom{n}{p}$ summing to $1$, and augmented $(2n+1)\times(2n+1)$ skew covariance matrix structure for parity-indefinite $\ket{+}^{\otimes n}$ features ($M_s \in \{\{1,2,3\}, \{1,2,3,4\}\}$).
2. **Depth-1 PQC $\equiv$ Doubled-Mode Matchgate Kernel Equivalence (Sec. 4.1):**
   - Verified block determinant condition $\det G(A, B) = \det A \cdot \det B = 1$ with rational orthogonal blocks (`(3/5, 4/5)`, `(5/13, 12/13)`) and the doubled-mode embedding $\ket{0}\mapsto\ket{00}, \ket{1}\mapsto\ket{11}$ ($B=A$), explaining why `fPQC` ties unrestricted `PQC` on $28/31$ classification configurations when validation selects depth-1 circuits.
3. **Hyperparameter Search Audit & NIF-Ising Scaling (Tables 2, 4, 5):**
   - Audited all $10$ model rows of Table 2: total `120` hyperparameter points, `71,840` total runs (`620 * Points` full coverage for `IQP`, `fIQP`, `QKS`, `fQKS`, `Vanilla`, `VanillaMpf+`, `AngleMpf`; skipped runs due to qubit allocation verified cleanly on `PQC` `-1200`, `fPQC` `-1200`, `VanillaMpf` `-160`).
   - Verified NIF-Ising Ising coupling vector dimension $\binom{n}{2}$ vs trainable SPTM dimension $K(2n^2 - n)$ (matching $\dim \mathfrak{so}(2n) = 2n^2 - n$), and confirmed NIF-Ising's top quantum/Hamiltonian test accuracy on `AG News` (`89.8%`), `CIFAR2` (`85.5%`), and `Fashion` (`87.8%`), trailing only `HAM` on `IMDb` (`85.5%` vs `88.1%`).
