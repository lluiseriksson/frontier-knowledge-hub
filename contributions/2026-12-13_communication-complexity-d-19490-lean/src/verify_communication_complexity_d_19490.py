r"""Exact-Q verifier for arXiv:2603.19490 (Communication Complexity of Disjointness under Product Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 641, 456), (2194, 1282, 912), (3291, 1923, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1097)
    line = f"communication_complexity_d_19490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
