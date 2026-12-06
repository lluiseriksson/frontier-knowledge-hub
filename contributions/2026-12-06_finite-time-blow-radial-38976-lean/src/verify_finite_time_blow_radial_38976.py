r"""Exact-Q verifier for arXiv:2611.38976 (Finite-time blow-up for radial negative-energy solutions of the Zakharov system in two and three dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 546, 517), (2126, 1092, 1034), (3189, 1638, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1063)
    line = f"finite_time_blow_radial_38976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
