# Tilings of Integer Sets of Prime-Power Cardinality (`arXiv:2611.22849`)

**Paper:** *Tilings of integer sets of prime-power cardinality* (Wenchuan Hu, Chao Wang, Erxiao Wang, Fuhai Zhu, arXiv:2611.22849).

## Verified Mathematical Content

1. **Fundamental Period Set & Cyclotomic Criterion (`thm:periods`):** Exact $\mathbb{Z}[x]$ check of $\mathcal{M}(A) = \{Pd : d \mid D\} = \{M : P \mid M, \Phi_M \mid A(x)\}$.
2. **CRT Fibre Classification & Partition Counts (`thm:classification`, `cor:tile-partition-counts`, `ex:tile-partitions-24`):** Complete exhaustive verification of all **512** tilings in $\mathbb{Z}_{24}$ (**504** exact-period 24 tilings partitioning into 2 period-2 classes $\times$ **60** + 6 period-6 classes $\times$ **64**) and **8** period-8 tilings for $A=\{0,3,12,15\}$ ($P=8, D=3, \Delta_1 = \Delta_2 = 3$).
3. **Canonical Minimal-Diameter Tile $A^*$ (`thm:canonical`):** Exact $\mathbb{Z}[x]$ verification of $A^*(x) = \prod \Phi_p(x^{Q_i\Delta_i}) \mid A(x)$ and minimal diameter $(p-1)\sum Q_i \Delta_i \le \operatorname{diam}(A)$.

## Verification Artifacts

- `verify_prime_power_integer_tilings.py` — Pure-stdlib exact verifier (`python -W error`).
- `lean/PrimePowerIntegerTilings.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).
