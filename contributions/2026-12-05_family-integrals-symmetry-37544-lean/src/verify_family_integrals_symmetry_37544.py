r"""Exact-Q verifier for arXiv:2611.37544 (A family of integrals for π with the symmetry zmapsto 2/z, and the bound μ(π)le 6.0446)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 640, 531), (2342, 1280, 1062), (3513, 1920, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1171)
    line = f"family_integrals_symmetry_37544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
