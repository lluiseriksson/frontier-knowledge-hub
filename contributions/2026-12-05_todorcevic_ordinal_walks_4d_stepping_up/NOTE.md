# Cycle #563 — Stepping Up to Higher Dimensions (Ordinal Walks & 4D Strong Colorings)

- **arXiv:** [`2611.35292`](https://arxiv.org/abs/2611.35292) ([math.LO] / [math.CO])
- **Authors:** Stevo Todorcevic (University of Toronto / CNRS / SANU), Jing Zhang (University of North Texas)
- **Domain:** Set-Theoretic Combinatorics / Ramsey Theory / Minimal Walks on Ordinals
- **Slug:** `todorcevic_ordinal_walks_4d_stepping_up`

## Paper Summary & Combinatorial Verification Findings

Todorcevic and Zhang prove unconditionally in ZFC (`Thm. main`) the 4-dimensional strong coloring theorem $\omega_3 \not\to [\omega_1]^4_\omega$: there exists $c_3 : [\omega_3]^4 \to \omega$ attaining every color on every uncountable subset $\Gamma \subseteq \omega_3$. The proof synthesizes three ZFC stepping-up mechanisms matching the exhaustion trichotomy: (1) an $\omega_2$-special $\omega_3$-Aronszajn tree ($\square_{\omega_2}^*$, `Sec. 4`), (2) a weak Kurepa tree with $\ge \omega_3$ branches (`Sec. 5`), or (3) large continuum $2^\omega \ge \omega_3$ (`Sec. 6`), alongside Chang's conjecture equivalence (`Thm. Chang`) for $\omega_1$ colors:

1. **Minimal Walks Engine & Passing Transitivity (`Def. walks`, `Fact passing`, `Sec. 2`):**
   - Implemented an executable ordinal-walk simulator ($\operatorname{Tr}(\alpha,\beta)$, $\rho_2$, $\operatorname{tr}$, $\lambda_k$, $\chi$, $\eth_{\alpha,\beta}$) over diverse finite ladder $C$-sequences up to length $96$, exhaustively verifying `Fact passing`: whenever $\lambda(\beta,\gamma) < \alpha < \beta < \gamma$, $\operatorname{tr}(\alpha,\gamma) = \operatorname{tr}(\beta,\gamma)^\frown\operatorname{tr}(\alpha,\beta)$ and $\rho_2(\alpha,\gamma) = \rho_2(\beta,\gamma) + \rho_2(\alpha,\beta)$.
2. **Ultrametric Disagreement Classification & Oscillation Stepping (`Def. delta`, `Prop. deltaprime`, `Sec. 4–6`):**
   - Verified the ultrametric inequality $\min\{\Delta(a,b),\Delta(b,c)\} \le \Delta(a,c)$ explaining why all pairwise disagreement cases `(2b)`–`(2d)` and `(3a)`–`(3c)` exhaustively partition the tuple space $[\Gamma]^4$.
   - Verified `Prop. deltaprime` oscillation step-up construction (`osc(C_beta - Delta', C_{bar_beta} - Delta') = n + 1` over $n$ separating $J_j < I_j$ blocks) and Erdős–Hajnal–Rado finite stepping-up $N \not\to (n)^k_l \implies 2^N \not\to (2n+k-4)^{k+1}_l$ for concrete hypergraphs ($5 \not\to (4)^3_2 \implies 32 \not\to (7)^4_2$).
3. **Editorial Audit Note:** Flagged duplicate typo label spelling `\label{theoerem:...}` in `Final_Higher.tex` (`ll. 679, 993, 1205`)—purely LaTeX label naming, zero impact on mathematics.

## Verification Artifacts

- [`TodorcevicOrdinalWalks4DSteppingUp.lean`](TodorcevicOrdinalWalks4DSteppingUp.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) formalizing walk termination via strict descent, minimal-walk $\rho_2$ concatenation length additivity, ultrametric $\Delta$-transitivity and tie-breaking, Erdős–Hajnal–Rado dimension formula $2n + k - 4$, Moore diagonal dominance, constructive ZFC trichotomy elimination, and concrete verified finite $C$-sequence walk traces.
- [`verify_todorcevic_ordinal_walks_4d_stepping_up.py`](verify_todorcevic_ordinal_walks_4d_stepping_up.py): Pure-stdlib exact integer/set verifier (`python3 -W error`, zero floats) testing minimal-walk concatenation `Fact passing` across finite $C$-sequences, $\Delta / \Delta'$ & `osc(D, E)` invariants, ultrametric triple exhaustion, and an explicit Erdős–Hajnal–Rado $3\to 4$ stepping-up coloring test.
