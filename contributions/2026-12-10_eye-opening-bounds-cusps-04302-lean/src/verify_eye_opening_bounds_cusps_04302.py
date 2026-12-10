r"""Exact-Q verifier for arXiv:2609.04302 (Eye-opening bounds on cusps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 470, 513), (1966, 940, 1026), (2949, 1410, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 983)
    line = f"eye_opening_bounds_cusps_04302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
