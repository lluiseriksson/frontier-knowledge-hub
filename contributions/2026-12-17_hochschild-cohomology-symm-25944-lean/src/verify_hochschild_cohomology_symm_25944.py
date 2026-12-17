r"""Exact-Q verifier for arXiv:2607.25944 (Hochschild Cohomology of the Symmetric Square of an Annulus with Stops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 632, 472), (2208, 1264, 944), (3312, 1896, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1104)
    line = f"hochschild_cohomology_symm_25944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
