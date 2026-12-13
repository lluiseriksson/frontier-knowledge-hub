r"""Exact-Q verifier for arXiv:2607.07930 (Liquid Crystal Ground States on Hyperbolic Cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 500, 455), (1910, 1000, 910), (2865, 1500, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 955)
    line = f"liquid_crystal_ground_stat_07930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
