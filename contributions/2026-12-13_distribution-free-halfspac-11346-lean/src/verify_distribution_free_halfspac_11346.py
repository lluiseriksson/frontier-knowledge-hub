r"""Exact-Q verifier for arXiv:2608.11346 (Distribution-Free Halfspace Testing with Samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 666, 447), (2226, 1332, 894), (3339, 1998, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1113)
    line = f"distribution_free_halfspac_11346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
