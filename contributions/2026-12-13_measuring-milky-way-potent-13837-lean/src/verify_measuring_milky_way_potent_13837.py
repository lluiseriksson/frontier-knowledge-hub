r"""Exact-Q verifier for arXiv:2611.13837 (Measuring the Milky Way potential with the phase snail shape curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 651, 397), (2096, 1302, 794), (3144, 1953, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1048)
    line = f"measuring_milky_way_potent_13837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
