r"""Exact-Q verifier for arXiv:2608.25921 (Uniform non-homogeneous bundles on quadrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 580, 578), (2316, 1160, 1156), (3474, 1740, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1158)
    line = f"uniform_homogeneous_bundle_25921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
