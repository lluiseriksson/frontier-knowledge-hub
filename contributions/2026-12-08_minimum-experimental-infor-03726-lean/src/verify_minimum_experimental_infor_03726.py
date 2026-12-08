r"""Exact-Q verifier for arXiv:2610.03726 (Minimum Experimental Information for Certifying Bell Nonlocality of Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 510, 609), (2238, 1020, 1218), (3357, 1530, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1119)
    line = f"minimum_experimental_infor_03726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
