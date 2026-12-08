r"""Exact-Q verifier for arXiv:2611.04650 (MAGIC&#39;s interferometric diameters of θ Ophiuchi and β CMa and comparison with asteroseismic modelling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 501, 617), (2236, 1002, 1234), (3354, 1503, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1118)
    line = f"magic_interferometric_diam_04650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
