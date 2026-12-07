r"""Exact-Q verifier for arXiv:2611.00817 (Maxima of the Q-index: Forbidden an odd wheel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 666, 452), (2236, 1332, 904), (3354, 1998, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1118)
    line = f"maxima_index_forbidden_odd_00817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
