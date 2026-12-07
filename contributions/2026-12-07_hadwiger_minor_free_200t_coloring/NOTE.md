# Cycle #1400 — Every $K_{t+1}$-Minor-Free Graph Is $200t$-Colourable

- **Source:** [arXiv:2612.07294](https://arxiv.org/abs/2612.07294) (`math.CO` / `cs.DM`)
- **Authors:** Luke Postle, David R. Wood
- **Scope:** Exact rational (`fractions.Fraction`) and integer combinatorial verification of the Postle–Wood Hadwiger theorems (`thm:ordinary-main` $\chi(G) \le 200\,\mathrm{had}(G)$, `thm:main` list chromatic $\chi_\ell(G) \le 219\,\mathrm{had}(G)$) and structural preliminaries: Lemma `del:elementary` (degeneracy $\chi_\ell \le q+1$, vertex deletion $\chi_\ell(G-Z) \ge \chi_\ell(G)-|Z|$), Reed–Seymour fractional bound $\chi_f \le 2\,\mathrm{had}(G)$ (`pre:fractional`), Girão–Nguyen $(k+1)$-connected subgraph reduction $\chi(G) \ge \frac{49}{16}k$ (`pre:nguyen`), Thomas–Wollan $e(G) \ge 5\ell v(G)$ linking density (`pre:tw`), Kawarabayashi–Kostochka–Yu (`pre:kky`), and exhaustive chromatic/fractional/degeneracy verification across trees, outerplanar, wheel, $K_4$, Petersen, and $K_{3,3}$ graphs, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`/graph): [`verify_hadwiger_minor_free_200t_coloring.py`](verify_hadwiger_minor_free_200t_coloring.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`HadwigerMinorFree200tColoring.lean`](lean/HadwigerMinorFree200tColoring.lean)
