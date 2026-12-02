# Sweep #433 — `arXiv:2612.00894` (Fractional Hardy–Littlewood Maximal Operator on Finite Directed Graphs)

- **Contrib:** #416 | **OPP:** `OPP-2026-12-02-462` | **LEM:** `LEM-2026-12-02-14731`
- **Authors:** Shengzhe Lu & Fayou Zhao (`math.CO`)
- **Contribution:** `contributions/2026-12-02_directed_fractional_hl_maximal_sharp/`
- **Headline Improvements & Forensic Repairs:**
  - **Unified $2\times 2$ spectral theorem & SOS Rayleigh identities (all $n\ge 2$):** both $\overrightarrow{S_{I,n}}$ ($c=2^{2\alpha-2}$) and $\overrightarrow{S_{O,n}}$ ($c=n^{2\alpha-2}$) obey $\lambda^2-(1+nc)\lambda+c=0$ with exact extremizers $t=(\lambda-c)/c$, $y=(n-1)c/(\lambda-c)$, duality $ty=n-1$, coincidence $\|M_{0,\overrightarrow{S_{I,4}}}\|_2=\|M_{1/2,\overrightarrow{S_{O,4}}}\|_2=(1+\sqrt{3})/2$, and $n=2$ norm $\phi/\sqrt{2}$.
  - **5 genuine bugs refuted & repaired without floats:** Thm 2.5 missing `^{1/2}` (`6468>2116` violates Thm 2.2(iii)), Thm 2.5 line 816 wrong sign in $t$ ($t_{\mathrm{paper}}=5$ at $n=4,\alpha=0$ gives $13/7<1+\sqrt{3}/2$, `144<147`), Thm 2.7 two statement bugs (`140>49` violates Thm 2.3(iii)), Thm 2.6 proof Hölder reversal for $0<p<1$ ($M\tilde{f}(1)=1/6<1/3=Mf(1)$), and Thm 2.1(i) proof gap repaired + exhaustive audit of `20` ($n=3$) & `624` ($n=4$) weakly connected oriented graphs.
  - **Verification:** `verify_directed_fractional_hl_maximal_sharp.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `0830bfc8ce79106c47250073ae7595aa6b07796717e0c3231ea6bba959d19784`) + `DirectedFractionalHLMaximalSharp.lean` (`20/20` Lean 4.36.0 theorems, `2.61s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `7` axiom-free).
