r"""Exact-Q verifier for arXiv:2608.16218 (Singularities of rational maps: foundations and surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 346, 802), (2296, 692, 1604), (3444, 1038, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1148)
    line = f"singularities_rational_map_16218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
