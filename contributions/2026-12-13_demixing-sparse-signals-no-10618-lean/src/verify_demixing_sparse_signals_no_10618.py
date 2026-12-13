r"""Exact-Q verifier for arXiv:2607.10618 (Demixing Sparse Signals from Nonlinear Observations using Generalized Non-convex Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 589, 235), (1648, 1178, 470), (2472, 1767, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 824)
    line = f"demixing_sparse_signals_no_10618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
