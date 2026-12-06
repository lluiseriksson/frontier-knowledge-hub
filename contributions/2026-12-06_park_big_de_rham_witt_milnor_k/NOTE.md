# The Big de Rham–Witt Forms over Fields and Motives of Non-Reduced Schemes (Park, `arXiv:2512.01254`)

- **Cycle:** `980`
- **Date:** `2026-12-06`
- **Paper:** *The big de Rham-Witt forms over fields and motives of non-reduced schemes* (`vanishing.tex`)
- **Author:** Jinhyun Park
- **ArXiv:** `2512.01254` (`math.AG`, `math.KT`, `math.NT`)
- **Primary Lemma:** `park_big_de_rham_witt_milnor_k`
- **Verification:** `OVH Python (verify_park_big_de_rham_witt_milnor_k.py, -W error) + Lean 4.36.0 (ParkBigDeRhamWittMilnorK.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Characteristic-Free Milnor $K$-Theory / Big de Rham–Witt Isomorphism:**
   For an arbitrary field $k$ (specifically resolving the five-decade open case $\mathrm{char}(k) = p > 0$ where formal $\log / \exp$ fail!) and integers $m, n \ge 1$, proves via algebraic cycles that the relative improved (Gabber–Kerz) Milnor $K$-group of the Artin local $k$-algebra $k_{m+1} := k[t]/(t^{m+1})$ equals the Hesselholt–Madsen big de Rham–Witt forms:
   $$\widehat{K}^M_n\bigl(k[t]/(t^{m+1}), (t)\bigr) \simeq \mathbb{W}_m \Omega^{n-1}_k,$$
   recovering van der Kallen's $K^M_2(k[\epsilon]/(\epsilon^2), (\epsilon)) \simeq \Omega^1_{k/\mathbb{Z}}$ at $m = 1, n = 2$.
2. **Vanishing Cycles of Non-Reduced Motivic Cohomology & Extended $d\log$:**
   Interprets $\mathbb{W}_m \Omega^{n-1}_k$ precisely as the vanishing cycles of Elmanto–Morrow motivic cohomology of non-reduced schemes and constructs an extended logarithmic derivative map $d\log$ from Milnor $K$-theory of Artin rings to big de Rham–Witt forms.
