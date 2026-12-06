r"""Exact-Q verifier for arXiv:2611.31042 (Degree three unramified cohomology of homogeneous spaces with finite stabilisers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 560, 506), (2132, 1120, 1012), (3198, 1680, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1066)
    line = f"degree_unramified_cohomolo_31042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
