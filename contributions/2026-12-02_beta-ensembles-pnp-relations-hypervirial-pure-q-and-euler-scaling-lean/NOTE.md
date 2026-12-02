# Perturbative/Non-Perturbative Relations from $\beta$-Ensembles (`arXiv:2612.02271`): Pure-$\mathbb{Q}$ Hypervirial Verification through $O(g^5)$ & Lean 4.36.0 Scaling-Equivalence Proofs

- **Original Paper:** Ilmar Gahramanov (Boğaziçi University & Khazar University), *Perturbative/non-perturbative relations from $\beta$-ensembles*, [arXiv:2612.02271](https://arxiv.org/abs/2612.02271) (Dec 2026) — companion work to `arXiv:2611.41002` (Contribution #340).
- **Hub Attribution & License:** The cubic/quartic $\beta$-ensemble scaling identity, Krefl $\leftrightarrow$ Dunne–Ünsal equivalence, genus-two residue-preserving flow, and Appendix F/G expansions (including errata to `[Krefl1]` and `[GT]`) are explicitly credited to Ilmar Gahramanov. Independent pure-$\mathbb{Q}$ symbolic hypervirial verification and Lean 4.36.0 formalization are contributed by Lluis Eriksson (`editor@airr.science`, MIT for code/Lean, CC-BY-4.0 for notes).

## 1. Original Results Verified

1. **Exact Pure-$\mathbb{Q}$ Hypervirial Verification of the Quartic Oscillator (`Appendix F`):**
   - Independently solved the hypervirial recursion $(j+1)\langle q^{j+1}\rangle = 2jE\langle q^{j-1}\rangle - (2j+4)g\langle q^{j+3}\rangle + \frac{1}{4}j(j-1)(j-2)\langle q^{j-3}\rangle$ plus Hellmann–Feynman $\partial_g E = \langle q^4\rangle$ symbolically over $\mathbb{Q}[B]$ through $O(g^5)$: 100% exact fraction-for-fraction match with all 6 orders $E_0..E_5$ (including ground-state $B = 1/2$ values $-30885/128$ and $916731/256$) and all 4 orders $A_{4,1}..A_{4,4}$ via $a_{4,k} = \frac{1}{3k}\partial_B E_{k+1}$, independently confirming Gahramanov's $O(g^4)$ correction to `[GT]`.
2. **Exact Krefl $\leftrightarrow$ Dunne–Ünsal Equivalence via Euler Scaling (`Section 3.2` & `Appendix C`):**
   - Proved constructively in Lean 4 that under $\hbar\partial_\hbar A + \frac{2}{3}\delta\partial_\delta A = -B$ (`eq:mainresult`) and $B = 1 + j + 2N$, Krefl's relation $\frac{1}{\hbar}\partial_N E_p = -4\partial_\delta A$ is algebraically equivalent to Dunne–Ünsal's P/NP relation $\partial_B E_p = \frac{3\hbar}{\delta}(B + \hbar\partial_\hbar A)$ — and likewise for the Mathieu/Sine-Gordon model ($\hbar\partial_\hbar A + \Lambda\partial_\Lambda A = -2B$).
   - Verified the $(N, j) \leftrightarrow (B, j)$ expansions of $E_p$ and $A$ (confirming Gahramanov's $O(\hbar)$ correction to `[Krefl1]`) and all four Appendix G highest-degree-$j$ coefficients (`-7/2`, `41/4`, `-1151/24`, `8871/32`).
3. **Genus-Two Residue-Preserving Flow (`Appendix D`, `eq:Vtilde`):**
   - Proved identically in Lean 4 that $\widetilde{\mathcal{V}} = 2(a_4 - 2)\partial_{a_4} + 3a_3\partial_{a_3} + a_4(a_4 - 2)\partial_{a_2}$ annihilates the infinity residue $a_2 - \frac{1}{4}a_4^2$.

## 2. Independent Verification Artifacts

- **Zero-float Python verifier:** `src/verify_beta_ensemble_pnp.py` — `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: a712ae7136154c52`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** `lean/BetaEnsemblePNP.lean` — `lean -DwarningAsError=true`, `5/5` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free), `1.29s`.
