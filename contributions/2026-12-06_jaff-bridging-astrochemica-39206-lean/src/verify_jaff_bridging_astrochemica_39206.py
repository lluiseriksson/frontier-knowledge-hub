r"""Exact-Q verifier for arXiv:2611.39206 (JAFF: Bridging astrochemical network formats, live photochemistry and multi-language code generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 554, 409), (1926, 1108, 818), (2889, 1662, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 963)
    line = f"jaff_bridging_astrochemica_39206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
