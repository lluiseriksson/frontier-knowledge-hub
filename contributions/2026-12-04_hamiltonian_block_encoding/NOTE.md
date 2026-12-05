# Cycle #418 — Tolerant Hamiltonian Property Testing & Block Encoding (`arXiv:2611.41431`)

- **Paper:** *Hamiltonian Property Testing via Block Encoding* (Aprup Kale & John Kallaugher, NUS)
- **Domain / Scope:** `cs.CC` / `quant-ph` (`OV=0` untouched target)
- **Core Result:** Constructs an $\varepsilon$-accurate $(\mathcal{O}(\log^2(1/\varepsilon)), \mathcal{O}(n + \log(1/\varepsilon)), \varepsilon)$-block encoding of an unknown $n$-qubit Hamiltonian $H$ ($\|H\|_\infty \le 1$, $\mathrm{Tr}(H)=0$) using only forward uncontrolled time evolutions $e^{-iHt}$ in $\mathcal{O}(\log(1/\varepsilon))$ total evolution time and $\mathcal{O}(\varepsilon^{-1}\log^5(1/\varepsilon))$ queries, enabling $\widetilde{\mathcal{O}}(\|H\|_2^{-2})$ Pauli spectrum sampling and $\widetilde{\mathcal{O}}((\varepsilon_2-\varepsilon_1)^{-2})$ tolerant testers for $k$-locality, $s$-sparsity, $\Delta$-degree-boundedness, $k$-juntas, Pauli dimensionality, and Hamiltonian certification, alongside an $\Omega(\min((\varepsilon_2(\varepsilon_2-\varepsilon_1))^{-1}, 2^{n/2}/\sqrt{\varepsilon_2(\varepsilon_2-\varepsilon_1)}))$ lower bound.

## Exact Mathematical Audits & Verified Identities
1. **Coherent Pauli Averaging (`lem:controlization`):** Exhaustively verified $\frac{1}{4^n}\sum_{P\in\{I,X,Y,Z\}^{\otimes n}} P U P = \frac{\mathrm{Tr}(U)}{2^n} I^{\otimes n}$ over exact complex `Fraction` matrices for $n=1$ ($4$ Paulis) and $n=2$ ($16$ Paulis), plus symbolic $1$-qubit diagonal/off-diagonal proofs in Lean.
2. **Chebyshev Derivative Interpolation (`lem:interpolation`):** At $k \in \{1,2,3\}$, nodes $t_j = \frac{1-\cos(j\pi/k)}{2}$ are **exact rationals**:
   - $k=1$: $t=[0,1], w=[-1,1]$, $\sum |w_j| = 2 = 2\cdot 1^2$.
   - $k=2$: $t=[0,1/2,1], w=[-3,4,-1]$, $\sum |w_j| = 8 = 2\cdot 2^2$.
   - $k=3$: $t=[0,1/4,3/4,1], w=[-19/3,8,-8/3,1]$, $\sum |w_j| = 18 = 2\cdot 3^2$, reproducing $q'(0)$ identically for all $\deg q \le k$.
3. **Taylor Remainder Halving (`cor:approximation`):** Proved $a_k = \frac{2k^2}{(k+1)!} \le 6\cdot 2^{-k}$ via constructive universal `Nat` inequality $2(m+4)^2 \le (m+3)^2(m+5)$ ($k = m+3 \ge 3$).
4. **Parseval–TV & Tolerant Gap Scaling:** Verified the Cauchy–Schwarz TV bound $\|\widehat{\mathcal{D}}-\mathcal{D}\|_{\mathrm{TV}} \le \frac{2\|\widetilde{H}-H\|_2}{\|H\|_2}$ via the parallelogram identity $(u-v)^2+(u+v)^2 = 2(u^2+v^2)$ and tolerant variance reduction $\frac{\varepsilon_2^2}{(\varepsilon_2^2-\varepsilon_1^2)^2} \le \frac{1}{(\varepsilon_2-\varepsilon_1)^2}$.
5. **Random-Ensemble Failure Budget (`lem:random-farness`):** Exact rational check $\frac{5}{64} + \frac{1}{4} = \frac{21}{64} < \frac{1}{3}$ and surviving diagonal weight $(\frac{3}{8}-\frac{1}{8})\alpha^2 = \frac{1}{4}\alpha^2$.

## Verification Summary
- Python verifier (`python -W error`, pure-stdlib zero-float): `verify_hamiltonian_block_encoding.py` -> `OVERALL: ALL PASS` (`CERT_SHA256 = 3f6625997082eb0e9c2cf536dc0f2096824c226bc1f982161232fa082651b614`)
- Lean 4.36.0 (`-DwarningAsError=true`): `HamiltonianBlockEncoding.lean` -> `20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`
