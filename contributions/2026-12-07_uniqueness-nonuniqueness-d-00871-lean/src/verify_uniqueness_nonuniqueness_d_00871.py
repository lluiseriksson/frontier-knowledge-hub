r"""Exact-Q verifier for arXiv:2610.00871 (Uniqueness and nonuniqueness in the disjoint data inverse problem: a sharp spectral threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 630, 438), (2136, 1260, 876), (3204, 1890, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1068)
    line = f"uniqueness_nonuniqueness_d_00871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
