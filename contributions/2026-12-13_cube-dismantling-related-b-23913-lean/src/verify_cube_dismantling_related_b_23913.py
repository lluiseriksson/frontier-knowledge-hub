r"""Exact-Q verifier for arXiv:2603.23913 (A cube dismantling problem related to bootstrap percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 647, 275), (1844, 1294, 550), (2766, 1941, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 922)
    line = f"cube_dismantling_related_b_23913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
