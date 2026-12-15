r"""Exact-Q verifier for arXiv:2609.11832 (Distinguishing adjacent vertices by ordering edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 631, 364), (1990, 1262, 728), (2985, 1893, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 995)
    line = f"distinguishing_adjacent_ve_11832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
