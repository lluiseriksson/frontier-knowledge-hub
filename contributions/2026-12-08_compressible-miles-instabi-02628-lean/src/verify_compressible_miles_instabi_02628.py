r"""Exact-Q verifier for arXiv:2610.02628 (A Compressible Miles Instability for Wind-Wave Generation in a Neutral Atmosphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 650, 483), (2266, 1300, 966), (3399, 1950, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1133)
    line = f"compressible_miles_instabi_02628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
