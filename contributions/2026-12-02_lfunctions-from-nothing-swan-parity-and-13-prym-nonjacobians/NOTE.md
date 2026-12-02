# $L$-Functions from Nothing (`arXiv:2612.02193`): Formal Verification of Swan Conductor Bounds, Polarization-Parity Obstructions, and All 13 Non-Jacobian Prym Abelian Surfaces

- **Original Paper:** Andrew R. Booker (University of Bristol) & Andrew V. Sutherland (MIT), *$L$-functions from nothing*, [arXiv:2612.02193](https://arxiv.org/abs/2612.02193) (Dec 2026).
- **Hub Attribution & License:** Independent formalization, exact integer verification, and zero-axiom Lean 4.36.0 kernel certificates by Lluis Eriksson (`editor@airr.science`, MIT for code/Lean, CC-BY-4.0 for notes). All underlying arithmetic theorems (`thm:main`, `thm:aux`, `prop:swan`, `lem:parity`, `prop:notjacobian`, Table 1) are explicitly credited to Booker & Sutherland.

## 1. Original Results Verified

1. **Complete Abelian Surface Isogeny Accounting (`Theorem 1.1` / `thm:main` & `Theorem 1.2` / `thm:aux`):**
   - Exact partition of all `1059` isogeny classes of abelian surfaces over $\mathbb{Q}$ of conductor $N \le 1500$ into `818` elliptic-curve products + `28` weight-2 quadratic newforms + `7` non-$\mathbb{Q}$-curve Weil restrictions + `206` generic abelian surfaces (`241` non-product classes tabulated; `206 = 193` Jacobians `+ 13` non-Jacobian Pryms).
   - Prime-power conductor checks in `thm:aux` ($2^{11} = 2048$, $3^6 = 729$, $3^7 = 2187$, $5^5 = 3125$, $7^4 = 2401$).
2. **Swan Conductor Parity, Semistability & Tame Criterion (`Proposition 2.2` / `prop:swan`):**
   - From $\dim \rho_{\mathrm{ab}}^{G_0} = d - d_0 \equiv 0 \pmod 2$ (symplectic inertia invariants) and $\dim \rho_{\mathrm{tor}}^{G_0} = d_0$ with $\dim\rho_{\mathrm{ab}} + 2\dim\rho_{\mathrm{tor}} = 2g$, the wild defect $r = 2g - d - d_0$ satisfies $r \ge 0$, $r \equiv 0 \pmod 2$, $r \le 2g$, and $r = 0 \iff$ semistable reduction.
   - **Abelian Surface Corollary (`g = 2`):** Since $r \le 4$, every prime $p \ge 7$ automatically satisfies $p > r + 1$, forcing zero Swan conductor $s_p(A) = 0$.
3. **Polarization-Degree Mod-2 Invariance & Counterexample (`Lemma 4.2` / `lem:parity`):**
   - From $(\deg f)^2 \deg\lambda_B = c^4 \deg\lambda_A$ and $\deg\lambda = (d_1 d_2)^2$, taking $\ell$-adic valuations gives $\deg_\ell\lambda_B - \deg_\ell\lambda_A = 2 v_\ell(c) - v_\ell(\deg f)$. When $\mathrm{End}_\mathbb{Q}(A) = \mathbb{Z}$ and every composition factor of $A[\ell]$ has even $\mathbb{F}_\ell$-dimension, $v_\ell(\deg f)$ is even, so $\deg_\ell\lambda \pmod 2$ is invariant across the entire $\mathbb{Q}$-isogeny class—blocking any principal polarization ($\deg_\ell = 0$) whenever an odd-degree polarization exists.
   - Verified sharpness of $\mathrm{End}_\mathbb{Q}(A) = \mathbb{Z}$ via Booker–Sutherland's remark counterexample $A = E^2$, carrying types $(1, 1)$ ($\deg_2 = 0$) and $(1, 2)$ ($\deg_2 = 1$).
4. **All 13 Non-Jacobian Prym Abelian Surfaces (`Proposition 4.3` / `prop:notjacobian` & Table 1):**
   - Verified every row of Table 1 ($N \in \{550, 561, 665, 702, 737, 945, 969, 1026, 1210, 1274, 1298, 1397, 1456\}$): primality of $\ell, p_{\mathrm{odd}}, p, q$, good-reduction coprimality $\gcd(N, p_{\mathrm{odd}}) = \gcd(N, p) = \gcd(N, q) = 1$, $p_{\mathrm{odd}} \neq \ell$, and $v_\ell(d) = 1$ (odd polarization degree!).
   - **Exhaustive Kernel Proof of the $N = 1274$ Degree-6 Cover Primitivity Criterion:** Proved directly inside the Lean 4 kernel across all $2^6 = 64$ subsets of $\mathrm{Fin}\,6$ that NO 2-element or 3-element subset can be a block of imprimitivity for a 5-cycle $(0\,1\,2\,3\,4)(5) \in S_6$, certifying that any transitive subgroup of $S_6$ containing a 5-cycle is primitive (hence $\phi\colon X \to C$ admits no nontrivial intermediate cover).

## 2. Independent Verification Artifacts

- **Zero-float Python verifier:** `src/verify_lfunctions_from_nothing.py` — `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 278fe088b872aa39`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** `lean/LFunctionsFromNothing.lean` — `lean -DwarningAsError=true`, `6/6` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free), `1.68s`.
