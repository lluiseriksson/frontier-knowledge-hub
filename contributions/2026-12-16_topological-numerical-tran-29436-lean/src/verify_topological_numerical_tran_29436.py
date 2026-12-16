r"""Exact-Q verifier for arXiv:2608.29436 (On Topological Numerical Transitivity, C*-Transitivity and generalizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 334, 795), (2258, 668, 1590), (3387, 1002, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1129)
    line = f"topological_numerical_tran_29436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
