# Audit & Verification Note — arXiv:2612.06204

**Title:** Shallow quantum circuits beat prime modular circuits  
**Authors:** Michael de Oliveira & Min-Hsiu Hsieh (Hon Hai / Foxconn Quantum Computing Research Center)  
**arXiv ID:** `arXiv:2612.06204` (`cs.CC` / `quant-ph`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #315 (Sweep `#4689`, Contrib `#4587`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — complete line-by-line audit of `main.tex` (lines 1–1980) verifies the first unconditional search-problem separation between plain constant-depth linear-size quantum circuits ($\QNC^0$ over fixed finite gate sets) and $\AC^0[p]$ for every fixed prime $p$, avoiding quantum advice, unbounded fan-in quantum gates, interleaved classical postprocessing, or interaction.

Key technical checks verified from source:
1. **Binary & Odd-Prime Rotating-Board Games (`Section 3`, `Propositions 3.3, 3.4`):**
   - For $p=2$, identifying $\mathbb{F}_2^2 \cong \mathbb{F}_4 = \mathbb{F}_2[\omega]/(\omega^2+\omega+1)$ maps turns to $\omega z$ and $J(z) = z^2$, converting the walk validity into $z_n + \omega^t z_n^2 = \omega^{2t}$.
   - For odd primes $p$, selecting least nonsquare $d$ and primitive generator $\gamma \in \mathbb{F}_{p^2}^\times$ sets $\ell_t = \{c\gamma^{pt} : c \in \mathbb{F}_p\}$ so winning is exact non-collinearity $\Omega(\gamma^{pt}, z_n) \neq 0$.
   - Every valid answer remains consistent with multiple modular input sums $t \bmod (p+1)$, preventing decision-problem reductions while retaining algebraic structure.
2. **Exact $\QNC^0$ Gate-Teleportation Chain Solvers (`Section 4`, `Theorems 4.2, 4.5`, `Lemmas 4.1, 4.4`):**
   - **Qubit Clifford+$T$ ($p=2$):** Exact identities $E^2 = I$, $G^3 = -I$, $EGE = G^{-1}$, and all 12 trace evaluations of $\tr(\sigma(z) G^t E)$ establish 100% probability on winning walks without conditioning or postselection.
   - **Native Qudit Clifford+$T_p$+$H_\pm$ (odd $p$):** $U = S_p^g M_\beta H_p^\dagger S_p^g$ with $\beta = ds$, $g = r/\beta$ realizes $U D(v) U^\dagger = D(R(v))$ exactly (including phases); the 3-register endpoint unitary $U_{\mathrm{end}}$ (which uses a single $H_\pm$ per board) is exactly unitary and annihilates every losing final push $\ket{-h_1, -h_2, s}$ across all three regimes ($t = 0$, $t = (p+1)/2$, and $r' \neq \pm 1$).
3. **Direct Razborov–Smolensky + Character Rank Lower Bound (`Section 5` & `Appendix A`, `Lemmas 5.1, 5.2, 5.3, 5.4`, `Theorems 5.5, 6.1`):**
   - Every rotation frequency $\beta$ in $\mathcal{E}_j(x, y)$ stays strictly between $1$ and $p$ modulo $p+1$ across all indices and changes at most $p-1$ times, leaving at least one of the $p$ contiguous blocks constant and nonzero.
   - Bit-encoding degree $D = (p-1) w_p \max\{1, (p-1)r\}^d$ cuts off character frequencies with $\operatorname{wt}(\nu) > D$; the block-lead potential $\Phi(\alpha) = \sum_{j=1}^k m_j(\alpha)$ is $2$-Lipschitz in Hamming distance, forcing $\Phi(\alpha+\beta+\nu) < \Phi(\alpha)$ when $m_{j(\alpha)}(\alpha) > 2D$ and guaranteeing linear independence of $\{F_\alpha\}_{\alpha \in \mathcal{A}}$ directly over $\mathbb{F}_{p^2}$.
   - With Chebyshev + Stirling near-tie estimates on $p$ independent blocks ($\rho_{p,n,D} \ge q^{-p} - A_p(D+1)/\sqrt{n}$) and $k = n$ repeated boards ($N = \Theta_p(n^2)$), randomized $\AC^0[p]$ circuits of depth $d$ and size $\exp(\gamma N^{1/(4d)})$ succeed with probability at most $\exp(-\Omega(N^{1/(4d)}))$.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_shallow_quantum_modp.py`):**
   - Pure stdlib `int` & `fractions.Fraction`.
   - Exact matrix algebra over $\mathbb{Q}[i, \sqrt{2}]$ for $p=2$: verifies $E^2=I$, $G^3=-I$, $EGE=G^{-1}$, all 12 cases of `Lemma 4.1`, and exhaustive amplitude simulation across all $3^n$ turn strings and $4^{n+1}$ measurement transcripts ($n=2, 3$).
   - Exact cyclotomic field arithmetic over $\mathbb{Q}(\eta_p)$ modulo $\Phi_p$ for $p=3$ and $p=5$: verifies Weyl commutation across all $p^4$ pairs, $U D(a,b) U^\dagger = D(R(a,b))$ across all $p^2$ cells, full $p^3 \times p^3$ unitarity of $U_{\mathrm{end}}$ ($27\times 27$ for $p=3$, $125\times 125$ for $p=5$), and exhaustive `Lemma 4.4` losing-push cancellation across all $(z_*, t, h)$.
   - Verifies whole-block constant nonzero turn frequency property (`Lemma 5.1`) and strict $\Phi(\alpha+\beta+\nu) < \Phi(\alpha)$ margin descent (`Lemma 5.3`).
   - Emits `certificates/shallow_quantum_modp_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/ShallowQuantumModP.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` across all 20 theorems.
