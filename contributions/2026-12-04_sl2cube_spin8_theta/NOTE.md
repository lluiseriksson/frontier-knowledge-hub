# Audit & Verification Note — arXiv:2612.06257

**Title:** The dual pair $\mathrm{SL}_2^3/\mu_2^\Delta \times \mathrm{Spin}_8$ (1): principal series  
**Author:** Yiyang Wang (Kyoto University)  
**arXiv ID:** `arXiv:2612.06257` (`math.NT`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #320 (Sweep `#4694`, Contrib `#4592`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — all exceptional dual-pair structure constants, $D_4$ root/coroot computations, Siegel/Heisenberg/3-step modulus exponents, $R$-group classification ($|R_{\bm{\chi}}| \in \{1,2,4\}$), big-theta full-principal-series matching, Weissman (2006) error diagnosis, and the multiplicity-two counterexample $\dim \Hom_{\mathrm{G}_2(F)}(\pi_\chi, \mathbf{1}) = 2$ verify completely with zero mathematical defects found.

Key components audited from source (`A13_D4_1.tex`, 3,735 lines):
1. **Freudenthal Magic Square & Triality Siegel Model (`Sections 2–3`, `Lemmas 3.3–3.5`):**
   - Vinberg decomposition $\mathfrak{g}_{J_B} \simeq (\mathfrak{h}_B \oplus \mathfrak{g}_E) \oplus \bigoplus_{i=1}^3 (B_i \otimes \mathbb{O}_i)$ matches $\dim \mathfrak{e}_7 = 133 = (3\times 3) + 28 + 3\times (4\times 8)$, and the Jacobson–Morozov $\mathfrak{e}_6$-Siegel grading gives $\dim \mathfrak{n} = 3 + 3\times 8 = 27 = \dim J_{\mathbb{O}}$.
   - Subtle coordinates $\gamma = (\gamma_1,\gamma_2,\gamma_3)$ with $\gamma_1(t) = a_2 a_3 c^{-1}$, $\gamma_2(t) = a_3 a_1 c^{-1}$, $\gamma_3(t) = a_1 a_2 c^{-1}$ reconcile Heisenberg action $\det(g)^{-1} g_1 v_1 \otimes g_2 v_2 \otimes g_3 v_3$ and prove $\det_{\overline{\mathfrak{n}}}|_{T_H} = (\gamma_1\gamma_2\gamma_3)^{-9} = \delta_{B_H}^{-9}$, giving $|\det_{\overline{\mathfrak{n}}}|^{2/9}|_{T_H} = \delta_{B_H}^{-2}$ and $\delta_{B_H}^{-3/2}$ on $C_c^\infty(\Omega^\perp)$ in Section 6 (`Theorem 6.6`).
2. **$D_4$ Parabolics, $R$-Group Classification & Period Comparison (`Sections 3–7`):**
   - Standard roots $\alpha_0 = \delta_1-\delta_2 = \varepsilon_2-\varepsilon_3$, $\alpha_i = \delta_2-2\varepsilon_i$ satisfy $\beta_0 = 2\alpha_0+\alpha_1+\alpha_2+\alpha_3 = \omega_0$ ($\det|_{T_M}=\beta_0$), $\delta_{P_E} = |\det|^5$, and $\delta_{Q_E} = |\mathcal{N}_{E/F}|^3$.
   - Exhaustive subgroup check confirms $|R_{\bm{\chi}}| \in \{1,2,4\}$ for self-dual unitary $\bm{\chi}|_{\Delta F^\times}=\mathbf{1}$ (`Proposition 4.1`), with transitive $S_3$ triality permutation on $\{w_{12},w_{23},w_{13}\}$ when $|R_{\bm{\chi}}|=4$.
   - Twofold error in Weissman (`wei06`, *Amer. J. Math.* 128) is pinpointed exactly: both the $\gamma$-twist $\bm{\lambda}=(\chi_2\chi_3,\chi_3\chi_1,\chi_1\chi_2)$ vs $\bm{\chi}$ and the modulus exponent $\delta_{Q_E}^{-3/2}$ vs true $\bm{\chi}^{\natural}$ (`Theorem 6.6` & `Section 8.2`).
3. **Multiplicity-Two Counterexample for $(\mathrm{Spin}_8, \mathrm{G}_2)$ (`Section 9`, `Proposition 9.3`, `Theorem 9.7`):**
   - Standard module equivalence $I_B^{G_E}(\eta_\chi) \simeq I_{P_E}(\bm{\sigma}_\chi, 1)$ verified via the 4-step rank-1 intertwining chain $s_{\alpha_1} s_{\alpha_0} s_{\alpha_2} s_{\alpha_3}\eta_\chi = \eta_\chi'$ with coroots $\{\chi\nu^{-1}, \chi\nu^{-1}, \chi^2\nu^{-1}, \chi^2\}$ avoiding $\nu^{\pm 1}$ whenever $\chi$ is unitary and $\chi^2\neq\mathbf{1}$.
   - $\mathrm{GL}_3$ Jacquet filtration complement $\nu^{-1}\boxtimes\mathbf{1}\boxtimes\nu$ (`Lemma 9.4`), 8-term open-orbit Jacquet module $(\bm{\sigma}_\chi)_{N_1}|_{L_1}$ yielding **exact multiplicity 2** for $\nu^{3/2}$ from $(\mathbf{1},\mathbf{1},\mathbf{1})$ and $(\chi^{-2},\chi,\chi)$ (`Corollary 9.9`), vanishing of $\Hom(K_1(\chi),\mathbf{1})=0$ across all 5 orbits, and exact $w_{\bP} = w_0 w_0^{\bM}$ verification of $K_0(\chi) \simeq K_1(\chi^{-1})$ (9 inversion roots, $\ell(w_{\bP})=9$, $\ell(w_{\bP}s_{\alpha_0})=10$).

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_sl2cube_spin8_theta.py`):**
   - Pure stdlib `int` & `fractions.Fraction`.
   - Exhaustively computes from first principles: $D_4$ root system ($|\Phi|=24, |\Phi^+|=12$), $W(D_4)$ ($|W|=192$), exact modulus sums for $P_E$ and $Q_E$, $E_7$ Vinberg & Siegel dimensions and weight sums, $\gamma$-coordinate character descent, all $R$-groups over $(\mathbb{Z}/2\mathbb{Z})^r$, exact 4-step Weyl intertwining sequence, $\GL_3$ Jacquet shuffles, open-orbit multiplicity count ($=2$), and all 9 inversion-root evaluations under $w_{\bP} = w_0 w_0^{\bM}$ for $K_0(\chi) \simeq K_1(\chi^{-1})$.
   - Emits `certificates/sl2cube_spin8_theta_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/SL2CubeSpin8Theta.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` on all 20 theorems.
