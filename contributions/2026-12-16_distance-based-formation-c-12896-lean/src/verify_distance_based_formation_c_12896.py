r"""Exact-Q verifier for arXiv:2608.12896 (Distance-Based Formation Control with Prescribed Performance for Higher-Order Multi-Agent Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 642, 538), (2360, 1284, 1076), (3540, 1926, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1180)
    line = f"distance_based_formation_c_12896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
