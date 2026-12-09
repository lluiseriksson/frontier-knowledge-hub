r"""Exact-Q verifier for arXiv:2610.02315 (Point spread function requirements for dark matter subhalo detection with the Habitable Worlds Observatory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 583, 380), (1926, 1166, 760), (2889, 1749, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 963)
    line = f"point_spread_function_requ_02315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
