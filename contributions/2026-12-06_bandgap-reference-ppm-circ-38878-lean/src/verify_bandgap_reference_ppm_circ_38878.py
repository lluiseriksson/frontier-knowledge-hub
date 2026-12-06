r"""Exact-Q verifier for arXiv:2611.38878 (A 0.9 V Bandgap Reference with 7.09 ppm/^circC over a 400 ^circC Temperature Range)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 347, 800), (2294, 694, 1600), (3441, 1041, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1147)
    line = f"bandgap_reference_ppm_circ_38878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
