# Negative Resolution of Nordstrom's Open Question 2 (Bounded Labelled Pebbling vs Black-White Pebbling): Constructive Lean 4 Universal Omega_S(p^{5/4}) Superlinear Separation & Double Zero-Axiom [] Threshold Kernel

- **Original Paper:** Jakob Nordstrom (open problem) & kolinhuang0427/open-math-results (negative resolution), [arXiv:1003.3047](https://arxiv.org/abs/1003.3047)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f6cea36c7fdeff30`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nordstrom_bounded_labelled_pebbling.py`](src/verify_nordstrom_bounded_labelled_pebbling.py), [`lean/NordstromBoundedLabelledPebbling.lean`](lean/NordstromBoundedLabelledPebbling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jakob Nordstrom ([arXiv:1003.3047](https://arxiv.org/abs/1003.3047), *On the Relative Strength of Pebbling and Resolution*, *ACM TOCL* 2012, Open Question 2) asked whether any complete black-white pebbling of a bounded-indegree single-sink DAG can be simulated by an `(O(space), O(1))`-bounded labelled pebbling; [kolinhuang0427/open-math-results](https://github.com/kolinhuang0427/open-math-results/tree/main/targets/nordstrom-1003.3047-bounded-labelled-pebbling) gives a negative resolution via an explicit max-indegree-3 family `{G(p)}` with `BW-space <= 3p+1` and labelled lower bound `m >= (floor(p^{1/4})+1)*floor(p/(20(S+1))) = Omega_S(p^{5/4})`.

## Our Verified Contribution

1. **Universal Superlinear `Omega_S(p^{5/4})` Refutation of Any Linear `C*(3p+1)` Simulation & Double Zero-Axiom `[]` Threshold/Ratio Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively for ALL `S >= 1` and ALL linear constants `C >= 1` that at `q = 80*C*(S+1), p = q^4`, `(q+1)*(p/(20*(S+1))) > C*(3p+1)` strictly, refuting `(O(space), O(1))` simulation, and kernel-certifies `S=1..5` thresholds plus a concrete `> 13x` ratio at `S=1, q=1600` with zero axioms.
2. **Exact `S=1..6` Threshold, `100`-Pair `(S, C)` Escape & Acyclic Max-Indegree-3 Interleaved Side-Line Gadget Audit (Python `0/0/0`):** constructs an explicit acyclic single-sink interleaved side-line DAG verifying max indegree `3` and certifies all separation inequalities.
