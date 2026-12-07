# Cycle #1397 — Determining Representations From Type A Irreducible Formal Characters

- **Source:** [arXiv:2612.07125](https://arxiv.org/abs/2612.07125) (`math.RT` / `math.NT`)
- **Authors:** Chun-Yin Hui, Jun Yu
- **Scope:** Exact integer and character-polynomial verification of Theorem `main1` formal-character coincidences for type $A$ irreducible representations: exact Laurent character & dimension equalities between $A_2$ self-dual representation $V(r, r)$ ($\dim = (r+1)^3$) and $A_1^S \times A_1^L$ decomposition $\bigoplus_{j=0}^r (S^j\mathrm{Std} \otimes S^j\mathrm{Std}) \oplus \bigoplus_{j=0}^{r-1} (S^{2r-j}\mathrm{Std} \otimes S^j\mathrm{Std})$ for $r=0..4$, $G_2$ coincidences $\mathrm{Adj}(A_2) \cong \mathrm{Std}_7 \oplus \mathbb{1}$ ($r=1, \dim 8$) and $\dim 27$ ($r=2$), $A_1$ hypercubic rectangular ambiguity $(S^r \oplus S^{r-1})$ vs $S^{2r}(\mathrm{Std})$ parity duality, and low-rank Lie accidental isomorphisms $B_2=C_2$, $D_2=A_1\times A_1$, $D_3=A_3$ (`sec 1.1.2`), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact integer polynomial): [`verify_type_a_irreducible_formal_characters.py`](verify_type_a_irreducible_formal_characters.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`TypeAIrreducibleFormalCharacters.lean`](lean/TypeAIrreducibleFormalCharacters.lean)
