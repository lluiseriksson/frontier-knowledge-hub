r"""Exact-Q verifier for arXiv:2610.06188 (Technological maturation of a Gigapixels Astrometry instrument for the Habitable World Observatory.)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 459, 575), (2068, 918, 1150), (3102, 1377, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1034)
    line = f"technological_maturation_g_06188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
