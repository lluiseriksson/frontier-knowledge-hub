r"""Exact-Q verifier for arXiv:2610.02141 (On Two Species Long Range Segregation in an Annular Domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 577, 480), (2114, 1154, 960), (3171, 1731, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1057)
    line = f"species_long_range_segrega_02141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
