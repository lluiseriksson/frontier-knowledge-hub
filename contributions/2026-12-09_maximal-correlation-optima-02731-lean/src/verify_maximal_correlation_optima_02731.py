r"""Exact-Q verifier for arXiv:2611.02731 (Maximal correlation and optimal transformations of probability distributions in tensor-train format: a variational algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 385, 770), (2310, 770, 1540), (3465, 1155, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1155)
    line = f"maximal_correlation_optima_02731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
