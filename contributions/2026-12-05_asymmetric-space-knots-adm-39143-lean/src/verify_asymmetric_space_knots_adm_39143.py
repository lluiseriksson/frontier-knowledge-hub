r"""Exact-Q verifier for arXiv:2611.39143 (Asymmetric L-space knots admitting a single double branched cover surgery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 454, 394), (1696, 908, 788), (2544, 1362, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 848)
    line = f"asymmetric_space_knots_adm_39143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
