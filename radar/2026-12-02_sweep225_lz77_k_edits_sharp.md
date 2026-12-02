# Radar Sweep #225 — LZ77 $k$-Edit Sensitivity: Prefix-Run Break-Elimination Bound, Edit-Type Exact $z \in \{1,2,3\}$ Bounds, Pure-Insertion Tightness & Binary/Ternary/$2k-1$ Equalities (`arXiv:2611.39263`)

- **Date (UTC):** 2026-12-02
- **Contribution:** `#203` ([`contributions/2026-12-02_lz77_k_edits_sharp/NOTE.md`](../contributions/2026-12-02_lz77_k_edits_sharp/NOTE.md))
- **Opportunity ID:** `OPP-2026-12-02-249`
- **Target Paper:** Shunsuke Inenaga, *"Tight bounds on the sensitivity of LZ77 under $k$ edits"* (`arXiv:2611.39263`)
- **Verification:** `python -W error contributions/2026-12-02_lz77_k_edits_sharp/src/verify_lz77_k_edits_sharp.py` -> `OVERALL: ALL PASS` (SHA-256 `71c451d4cf58d75ec3e9d1feae986a76b6fc20c8c2277aae43c12876c4447685`)
- **Lean 4.36.0:** `lean -DwarningAsError=true contributions/2026-12-02_lz77_k_edits_sharp/lean/LZ77KEditsSharp.lean` -> `EXIT=0` (**`18/18` theorems**, `1/18` 0-axiom, `2/18` `[propext]`-only, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — **SMASHES `800/800` UNBROKEN MILESTONE!!**)

## Key Advances Delivered
1. **Exact Slack-Decomposed Master Bound & 5 Necessary Equality Conditions:** Refines $z(T') \le 3z + 3k - 6$ by subtracting $(k-|E|) + (e_1+e_2-t_2) + \sum_{S_{\mathrm{unit}}}(2+e_i) + |S_{\mathrm{left}}| + (e_z + e_{z+1})$, proving trailing insertions contribute $\le +1$, last-factor edits $\le +2$, and equality forces all 5 slack terms to vanish.
2. **Prefix-Run Break-Elimination Bound (beating Inenaga by $\Omega(k-z) + 2d_{12}$):** Eliminating all breaks in $T[1..R_2-1] = a^{R_2-1}$ proves $z(T') \le (3z - 6 + m_{\mathrm{cross}} + \tau_z) + 2e_{12} - 2d_{12} + 3e_{\mathrm{mid}} + 2e_z + e_z' + e_{z+1}$, giving $4z + 2k - 7 - 2d_{12}$ for header-concentrated edits and exact $z = 3$ bounds ($2k+5$ for $e_3=0$, exact $k \ge 2$; $2k+6$ for $e_3=1$, exact $k \ge 6$). Verified across `3,185` mixed-edit alignments (`0` violations, max gain `+22`).
3. **Complete Exact Edit-Type Bounds for $z = 1, 2$:** $Z_{\max}(1; k_s, k_i, k_d) = 1 + k_i$ and $Z_{\max}(2; k_s, k_i, k_d) = 2(k_s + k_i) + 2$ (**zero deletion sensitivity**!).
4. **Pure-Insertion Tightness & Reduced-Alphabet Equalities:** Pure insertions attain exact $3z + 3k - 6$ for all $k \ge 2$; binary ($|\Sigma|=2$, $k=2, z=2 \to 6$), ternary ($|\Sigma|=3$, $k=2, z=3 \to 9$), and $|\Sigma|=2k-1$ ($k \ge 3$, beating $2k+1$) exact equalities — with an **in-kernel Lean 4.36.0 self-referencing LZ77 parser** certifying the binary/ternary/pure-insertion pairs!
