# Sweep #4694 — Dual Pair $\mathrm{SL}_2^3/\mu_2^\Delta \times \mathrm{Spin}_8$ & $(\mathrm{Spin}_8, \mathrm{G}_2)$ Multiplicity Two (`arXiv:2612.06257`, Cycle #320)

- **Date:** 2026-12-04
- **Author & Paper:** Yiyang Wang, *The dual pair $\mathrm{SL}_2^3/\mu_2^\Delta \times \mathrm{Spin}_8$ (1): principal series*, `arXiv:2612.06257` (`math.NT`)
- **Contribution:** [#4592 — `contributions/2026-12-04_sl2cube_spin8_theta/NOTE.md`](../contributions/2026-12-04_sl2cube_spin8_theta/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4717` | **Lemma ID:** `LEM-2026-12-04-333315680`
- **Verification:** **CLEAN PASS** — pure-stdlib zero-float first-principles $D_4 / E_7 / W(D_4)$ verifier `OVERALL: ALL PASS` (`14 ms`, SHA-256 `6ab138a5695e2ef89a9133fb798adea90d1cb607a36317509bada54402776c62`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Freudenthal/Vinberg $E_7$ & $D_4$ Root-System Arithmetic (`Sections 2–3`, `T1`–`T10`):** Exact verification of $\dim\mathfrak{e}_7=133$, Siegel grading $\dim\mathfrak{n}=27$, highest root $\beta_0=\omega_0$, $\delta_{P_E}=|\det|^5$, $\delta_{Q_E}=|\mathcal{N}_{E/F}|^3$, $\det_{\overline{\mathfrak{n}}}|_{T_H}=\delta_{B_H}^{-9}$, and $\gamma$-coordinate character descent $\chi^\flat$.
2. **Self-Dual Unitary $R$-Groups & Weissman (2006) Erratum (`Sections 4 & 8.2`, `T11`–`T12`):** Exhaustive subgroup verification yields $|R_{\bm{\chi}}|\in\{1,2,4\}$ and confirms the twofold correction to Weissman (`wei06`) Table 2 / Thm 4.10 ($\bm{\lambda}=(\chi_2\chi_3,\chi_3\chi_1,\chi_1\chi_2)$ twist + modulus exponent).
3. **$(\mathrm{Spin}_8, \mathrm{G}_2)$ Multiplicity-Two Counterexample (`Section 9`, `T13`–`T20`):** Verified the 4-step rank-1 Weyl chain for $I_B^{G_E}(\eta_\chi)\simeq I_{P_E}(\bm{\sigma}_\chi,1)$, $\mathrm{GL}_3$ shuffle complement (`Lemma 9.4`), 8-term open-orbit Jacquet multiplicity `= 2` (`Corollary 9.9`), Steinberg kernel $K_1(\chi)$ vanishing, and the 9-root inversion computation for $w_{\bP}=w_0 w_0^{\bM}$ establishing $K_0(\chi)\simeq K_1(\chi^{-1})$ (`Theorem 9.7`).
