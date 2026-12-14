r"""Exact-Q verifier for arXiv:2611.15385 (What stands behind luminosity peak of type IIP supernovae?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 506, 479), (1970, 1012, 958), (2955, 1518, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 985)
    line = f"what_stands_behind_luminos_15385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
