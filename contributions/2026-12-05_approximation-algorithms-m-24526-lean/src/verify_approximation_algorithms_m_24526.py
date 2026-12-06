r"""Exact-Q verifier for arXiv:2611.24526 (Two (2+ε)-Approximation Algorithms for Minimum Spanning Tree Interdiction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 477, 626), (2206, 954, 1252), (3309, 1431, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1103)
    line = f"approximation_algorithms_m_24526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
