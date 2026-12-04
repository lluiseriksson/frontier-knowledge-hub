# Cycle #366: Crane–Yetter Invariants of Pointed Categories, Kirby Diagrams, and Torsion Backgrounds (`arXiv:2612.04424`)

- **arXiv ID:** `2612.04424` (`math.GT`, `hep-th`, `math.QA`)
- **Contribution ID:** `contributions/2026-12-04_crane_yetter_kirby`
- **Target Theorem Milestone:** `6,280 / 6,280` cumulative machine-checked Lean 4.36.0 theorems

## Summary of Audited Claims & Exact Verifications

1. **Kirby Handle Formula for Pontryagin Square & Known Cases (`thm:handle`, `ex:kirbyRP2`, `thm:known`):**
   - Built an exact rational cyclotomic field engine $\mathbb{Q}(\zeta_m) \cong \mathbb{Q}[x]/(\Phi_m(x))$ with zero floating-point arithmetic.
   - Verified `thm:handle` and `thm:known(a)` across $S^4$, $S^1\times S^3$, $\mathbb{CP}^2$, $\overline{\mathbb{CP}}^2$, and $S^2\times S^2$, plus `ex:kirbyRP2` ($S^2$-bundles $X_f$ over $\mathbb{RP}^2$, $M = (2,0)$, $\Lambda = \begin{psmallmatrix} f & 1 \\ 1 & 0 \end{psmallmatrix}$) across $N\in\{2,4,6\}$, $f\in\{0,1,2,3\}$, and all $p \in \{0,\dots,2N-1\}$, matching $Z_{N,p}(X_f) = N(1 + [p\text{ even}](-1)^{f\cdot \frac{p}{2}\cdot \frac{N}{2}})$ identically (`116` checks).

2. **Bärenz–Barrett Factorisation Conjecture for Pointed Categories & Orthogonal Sums (`thm:BB`, `cor:BBsum`):**
   - Evaluated $\widehat{CY}_{\mathcal C}(X)$, $\widehat{CY}_{\mathcal C'}(X)$, and $\widehat{CY}_{\widetilde{\mathcal C}}(X)$ independently from the handle state sum across `5` test 4-manifolds ($S^2\times S^2$, $\mathbb{CP}^2$, and torsion families $X_{0}, X_{1}, X_{4,1}$), $N\in\{2,3,4,5,6\}$, and all levels:
     - Verified modularisable factorisation (`N` odd or $v_2(p)\ne v_2(N)$): `80` checks.
     - Verified non-modularisable fermionic symmetric centre factorisation ($N$ even, $v_2(p)=v_2(N)$, $\mathcal C'$ contains a fermion): `40` checks.
     - Verified orthogonal direct sums `(Z_4, q_1) \oplus (Z_6, q_2)` and `(Z_3, q_1) \oplus (Z_4, q_2)` directly over $Z_2(\mathbb Z_{n_1}\oplus \mathbb Z_{n_2})$ (`cor:BBsum`, `4` checks).

3. **Untwisted $q$-Form Duality & Torsion Background Shifts (`prop:qform`, `thm:background`, `cor:coupled`):**
   - Verified $Z_N^{(2)} = N^{\chi} Z_N^{(1)}$ and $Z_N^{(3)} = N^{-\chi} Z_N^{(0)}$ across `108` parameter tuples.
   - Verified `thm:background(c)` on torsion families $X_{k,1}$ ($T=\mathbb Z_{2^k}$, $N=p=2^a$): confirmed that the twisted Gauss sum $G_X(p; u)$ is non-zero at the **unique** shift class $u \equiv \tfrac{g}{2}\tau \pmod{gT}$, vanishing at $u=0$ iff $k \ge a$ (no Spin-$\mathbb Z_{2^a}$ structure).
   - Verified `cor:coupled`: coupling a degree-1 $\mathbb Z_N$ gauge field through the Bockstein yields non-zero amplitude iff $k \le 2a-1$.

## Artifacts & Checks
- Python verifier: [verify_crane_yetter_kirby.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_crane_yetter_kirby/verify_crane_yetter_kirby.py) (`python -W error`, pure stdlib exact $\mathbb{Q}(\zeta_m)$, zero floats)
- JSON certificate: [cert_crane_yetter_kirby.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_crane_yetter_kirby/cert_crane_yetter_kirby.json)
- Lean 4.36.0 proof: [CraneYetterKirby.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_crane_yetter_kirby/CraneYetterKirby.lean) (`20` theorems, `lean -DwarningAsError=true`, zero `sorry`, zero warnings, zero `Classical.choice`)
