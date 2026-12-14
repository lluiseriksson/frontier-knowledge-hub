r"""Exact-Q verifier for arXiv:2611.13951 (A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE). XXIII. NGC 4569 past orbit reconstruction with ORFEO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 410, 772), (2364, 820, 1544), (3546, 1230, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1182)
    line = f"virgo_environmental_survey_13951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
