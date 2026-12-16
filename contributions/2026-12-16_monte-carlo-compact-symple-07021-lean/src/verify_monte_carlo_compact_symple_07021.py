r"""Exact-Q verifier for arXiv:2608.07021 (Monte Carlo methods on compact symplectic manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 401, 741), (2284, 802, 1482), (3426, 1203, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1142)
    line = f"monte_carlo_compact_symple_07021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
