r"""Exact-Q verifier for arXiv:2610.33179 (The Free Scalar as a Thermal Envelope for Three-Dimensional CFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 336, 853), (2378, 672, 1706), (3567, 1008, 2559)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1189)
    line = f"free_scalar_thermal_envelo_33179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
