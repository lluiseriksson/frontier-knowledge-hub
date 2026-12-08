# Probability Is Not a Percentage: Measure, Value and Representation in Probability Models (`arXiv:2612.11325`)

- **Cycle:** `#1868` | **Contrib:** `#18379` | **Domain:** `stat.OT` (Foundations of Probability & Measure Theory)
- **Paper:** *Probability is not a percentage: measure, value and representation in probability models*, `arXiv:2612.11325`
- **Python Verifier:** [`verify_measure_ratio_probability_models.py`](./verify_measure_ratio_probability_models.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/MeasureRatioProbabilityModels.lean`](./lean/MeasureRatioProbabilityModels.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Normalized Measure--Ratio Correspondence (`Prop. trivial`):** Normalized ratios $\{R_\nu : \nu(A)/\nu(\Omega)\}$ over finite nonzero measures ($0 < \nu(\Omega) < \infty$) coincide identically with the set of probability measures $\{\mathbb{P}\}$.
2. **Laplace Counting Rule & Pointwise Non-Identity (`Cor. classico`, `Prop. pontual`):** On finite $\Omega$ with counting measure $\#$, $P$ is $\#$-proportional iff $P(\{\omega\}) = 1/\#\Omega$, while single-event agreement $P_1(A) = P_2(A) = 1/2$ fails to imply measure identity $P_1 = P_2$.
3. **Impossibility of Countable/Lebesgue Uniform Probabilities (`Cor. impossibilidades`):** Exact pigeonhole contradictions $n \cdot \varepsilon \le 1$ vs $n \cdot \varepsilon > 1$ prove that no countably additive uniform probability exists on $\mathbb{N}$ or $(\mathbb{R}, \mathcal{B})$.
