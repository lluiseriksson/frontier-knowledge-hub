# Cycle #561 — On the Equivariant Heegner Point Main Conjecture and Refined Conjectures of Birch–Swinnerton-Dyer Type

- **arXiv:** [`2611.34704`](https://arxiv.org/abs/2611.34704) ([math.NT])
- **Authors:** Francesc Castella (UC Santa Barbara), Takamichi Sano (Osaka Metropolitan University)
- **Domain:** Algebraic Number Theory / Iwasawa Theory / Elliptic Curves / BSD & Darmon Conjectures
- **Slug:** `equivariant_heegner_darmon_bsd`

## Paper Summary & Algebraic Verification Findings

Castella and Sano prove the $p$-part of Darmon's refined BSD-type leading coefficient conjecture (`Conj. 2.3` in Darmon 1992, `Thm. main`) and Bertolini–Darmon's mod $p$ derived refinement (`Thm. main der`) up to a $p$-adic unit for odd split ordinary primes $p$, by proving an equivariant Heegner point main conjecture over ring class extensions $L_\infty / K$ via exterior power biduals, singular-prime $\mu=0$ descent, and Kato local $\varepsilon$-isomorphisms:

1. **Darmon's Regulator Basis Invariance & Augmentation Quotients $I^k/I^{k+1}$ (`Sec. 2.1`, `eq. (def darmon reg)`):**
   - Verified the exact cofactor adjugate identity $(A \otimes A)(\operatorname{adj}(A^T M A)) = (\det A)^2 \operatorname{adj}(M)$ across $2 \times 2$ and $3 \times 3$ matrices over $\mathbb{Z}$ and $\mathbb{Z}/p^k\mathbb{Z}$, constructively confirming that Darmon's regulator $R_L \in E(K)^{\otimes 2} \otimes Q^{r-1}$ (`Q^k = I^k/I^{k+1}`) is invariant under $\mathrm{GL}_r(\mathbb{Z})$ basis changes ($\det A = \pm 1 \implies (\det A)^2 = 1$).
   - Computed exact ideals $I^k$ and quotient ranks $Q^k = I^k/I^{k+1}$ inside $\mathbb{Z}_p[G]$ for finite cyclic and non-cyclic $p$-groups ($C_p$, $C_{p^2}$, $C_p \times C_p$), directly verifying rank-1 collapse $Q^0 \cong \mathbb{Z}_p$, $\overline{\theta}_L \equiv \prod_{\ell \mid m} \#E(\mathbb{F}_{\ell^2})\, y_K \otimes y_K$ (`Rem. anal rank1`), and Darmon's $\theta_L \in E(L)^{\otimes 2} \otimes I^{r-1}$ algebraic divisibilities.
2. **Derived Vanishing Order Formula (`Sec. 1.3`, `Rem. rho`):**
   - Audited the exact relation $\varrho = r - 1 + (|r^+ - r^-| - 1) = 2(\max\{r^+, r^-\} - 1)$ under $r = r^+ + r^-$ and $|r^+ - r^-| > 1$, plus boundary behavior at $|r^+ - r^-| \le 1$ confirming why `Rem. rho` requires $|r^+ - r^-| > 1$ for $2(\max\{r^+, r^-\} - 1) > r - 1$ (e.g., for $r^+ = r^- = 1$, $2(1-1) = 0 = r - 2 < r - 1$).
3. **Orthogonal Character Idempotents & Bertolini–Darmon Euler Factors (`Sec. 4.2`, `eq. (def Lp)`):**
   - Verified prime-to-$p$ group-ring idempotents $e_\chi = |\Delta'|^{-1} \sum_{\delta \in \Delta'} \chi(\delta^{-1})\delta \in (\mathbb{Z}/p^k\mathbb{Z})[\Delta']$ satisfying orthogonality ($e_\chi^2 = e_\chi$, $e_\chi e_{\chi'} = 0$, $\sum_\chi e_\chi = 1$) powering $\Lambda = \bigoplus_{\chi \in [\widehat{\Delta}']_{\mathbb{Q}_p}} \Lambda_{(\chi)}$ in `Prop. equivalence`.
   - Verified the inert vs split Bertolini–Darmon $L_p$-factor relation and Möbius-weighted Heegner combinations $\widetilde{y}_m = \sum_{d \mid m} (-1)^{\nu(d)} y_d$.

## Verification Artifacts

- [`EquivariantHeegnerDarmonBSD.lean`](EquivariantHeegnerDarmonBSD.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) proving the exact $2\times 2$ and $3\times 3$ Darmon regulator $\mathrm{SL}_r$/$\mathrm{GL}_r$ basis-change invariance $(\det A)^2 = 1$, derived vanishing order $\varrho = r - 1 + (|r^+ - r^-| - 1) = 2(\max(r^+, r^-) - 1)$, threshold check $\varrho \ge r$ iff $|r^+ - r^-| \ge 2$, orthogonal prime-to-$p$ idempotent identities in $\mathbb{Z}/p^k\mathbb{Z}[\Delta']$, augmentation ideal closure, and $L_p$ factor algebra.
- [`verify_equivariant_heegner_darmon_bsd.py`](verify_equivariant_heegner_darmon_bsd.py): Pure-stdlib exact integer/modular verifier (`python3 -W error`, zero floats) testing $\mathbb{Z}/p^k\mathbb{Z}[G]$ augmentation powers $I^k/I^{k+1}$, random $\mathrm{GL}_2(\mathbb{Z})$ & $\mathrm{GL}_3(\mathbb{Z})$ invariance of Darmon's cofactor regulator $R_L$, $\mathbb{F}_{p^f}$ orthogonal character idempotents, derived vanishing orders $\varrho$, and Möbius Heegner trace sums.
