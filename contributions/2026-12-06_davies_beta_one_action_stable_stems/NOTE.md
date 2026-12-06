# Jack Morgan Davies (arXiv:2511.02324) — Revisiting the Beta_1-Action on 3-Primary Stable Stems

- **Source:** [arXiv:2511.02324](https://arxiv.org/abs/2511.02324) (`main__9_.tex`)
- **Author:** Jack Morgan Davies (Ruhr-Universität Bochum)
- **Domain:** Chromatic Homotopy Theory, Stable Homotopy Groups of Spheres & TMF

## Core Results

1. **Sharp 144-Periodic Vanishing and Nonvanishing Equivalences (`main:equivalences`):**
   Working at $p = 3$ with $\beta_1 \in \pi_{10} \mathbb{S}$ and divided $\beta$-elements $\beta_{i/j} \in \pi_{16i - 4j - 2} \mathbb{S}$, Davies proves simple unified proofs (via $\mathrm{BP}$-synthetic spectra, $\mathrm{TMF}$, Adams operation $\psi^2$, and the height-$2$ image-of-$J$ equalizer $\mathsf{J}^2 = \mathrm{eq}(\psi^2 - \mathrm{id}: \mathrm{TMF} \to \mathrm{TMF})$) for arbitrary $s_i, t \ge 0$:
   - $\prod_{i=1}^A \beta_{1+9s_i} \neq 0 \iff A \le 5$ (generalizing Toda and Shimomura);
   - $\beta_{2+9t} \prod_{i=1}^B \beta_{1+9s_i} \neq 0 \iff B \le 2$;
   - $\alpha_1 \beta_{2+9t} \prod_{i=1}^C \beta_{1+9s_i} \neq 0 \iff C \le 2$;
   - $[\alpha_1 \beta_{3/3}] \prod_{i=1}^D \beta_{1+9s_i} \neq 0 \iff D \le 1$.
2. **Generalized Higher-Product Nonvanishing & Mod-$\tau$ Hurewicz Image (`main:nonvanishing`, `main:vanishing`):**
   Establishes nonvanishing in $\pi_*\mathbb{S}$ for mixed products involving $\beta_{6+9s/3}$, $x_{81}^{(t)} = \langle \alpha_1, \alpha_1, \beta_{5+9t} \rangle$, and $[\alpha_1 \beta_{7+9t}]$ even when they vanish in $\mathsf{J}^2$ and $\mathrm{TMF}$, and classifies the exact divided $\beta$-families detected in the mod-$\tau$ Hurewicz image of $\mathsf{J}^2$ ($\beta_{1+9t}, \dots, \beta_{8+9t}$).

## Verification Summary

- `verify_davies_beta_one_action_stable_stems.py`: Exact integer arithmetic verification of every divided $\beta$-family stem degree $\deg(\beta_{i/j}) = 16i - 4j - 2$, all $7$ residue classes modulo $144 = 16 \cdot 9$ in Table 1 (`10, 26, 37, 74, 81, 82, 109`), Toda bracket shift $\deg(x_{81}^{(s)}) = |\beta_{5+9s}| + 2|\alpha_1| + 1 = 81 + 144s$, and every sharp vanishing/nonvanishing threshold in `main:equivalences` ($A \le 5$, $B \le 2$, $C \le 2$, $D \le 1$).
- `DaviesBetaOneActionStableStems.lean`: 20 Lean 4.36.0 theorems formalizing the divided $\beta$-family stem formulas, $144$-periodicity (`16 * 9 = 144`), Toda bracket shifts (`3 + 3 + 1 + 74 = 81`), and sharp product cutoff bounds (`5 < 6`, `2 < 3`, `1 < 2`) (zero bad axioms, zero `omega`).
