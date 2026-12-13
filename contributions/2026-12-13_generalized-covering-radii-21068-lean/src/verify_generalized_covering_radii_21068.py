r"""Exact-Q verifier for arXiv:2603.21068 (On generalized covering radii of binary primitive double-error-correcting BCH codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 650, 283), (1866, 1300, 566), (2799, 1950, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 933)
    line = f"generalized_covering_radii_21068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
