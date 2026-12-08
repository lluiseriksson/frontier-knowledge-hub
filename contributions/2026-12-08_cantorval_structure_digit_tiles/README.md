# The Cantorval Structure of Digit Tiles (`arXiv:2612.11349`)

- **Cycle:** `#1848` | **Contrib:** `#18359` | **Domain:** `math.DS` (Dynamical Systems & Fractal Geometry)
- **Paper:** *The Cantorval structure of digit tiles*, `arXiv:2612.11349`
- **Python Verifier:** [`verify_cantorval_structure_digit_tiles.py`](./verify_cantorval_structure_digit_tiles.py) (`python -W error`, zero-float exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/CantorvalStructureDigitTiles.lean`](./lean/CantorvalStructureDigitTiles.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Digit Tile Localization & Diameter Formula:** For integer base $Q > 1$ and finite digit set $\mathcal{D} \subset \mathbb{Z}$ with $d_{\min} = \min\mathcal{D}$ and $d_{\max} = \max\mathcal{D}$,
   $$\mathcal{F}(Q, \mathcal{D}) \subseteq \left[\frac{d_{\min}}{Q-1},\, \frac{d_{\max}}{Q-1}\right], \qquad L = \operatorname{diam}(\mathcal{F}) = \frac{d_{\max} - d_{\min}}{Q-1}.$$
2. **Shift Equivariance:** Translating the digit set by $p \in \mathbb{Z}$ shifts the digit tile identically:
   $$\mathcal{F}(Q, \mathcal{D} + p) = \mathcal{F}(Q, \mathcal{D}) + \frac{p}{Q-1},$$
   preserving the diameter $L$ and interval/Cantorval dichotomy.
3. **Consecutive Unit-Length Interval Dichotomy:** When $\mathcal{D}$ consists of $Q$ consecutive integers ($d_{\max} - d_{\min} = Q - 1$), $\mathcal{F}(Q, \mathcal{D})$ is an interval of exact length $1$; non-consecutive primitive digit systems yield Cantorvals with interior non-empty intervals and exterior accumulation gaps.
