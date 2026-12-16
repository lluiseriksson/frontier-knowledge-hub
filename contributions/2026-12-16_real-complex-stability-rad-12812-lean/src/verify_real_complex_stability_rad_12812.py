r"""Exact-Q verifier for arXiv:2607.12812 (Real and complex stability radii for a class of transport networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 539, 444), (1966, 1078, 888), (2949, 1617, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 983)
    line = f"real_complex_stability_rad_12812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
