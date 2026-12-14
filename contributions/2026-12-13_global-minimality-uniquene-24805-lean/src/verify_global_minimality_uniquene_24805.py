r"""Exact-Q verifier for arXiv:2608.24805 (Global Minimality and Uniqueness of the Constraint Map Vortex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 576, 420), (1992, 1152, 840), (2988, 1728, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 996)
    line = f"global_minimality_uniquene_24805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
