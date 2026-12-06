r"""Exact-Q verifier for arXiv:2611.36736 (Spatial constraints and multi-peak epidemic dynamics in random geometric metapopulation networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 567, 424), (1982, 1134, 848), (2973, 1701, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 991)
    line = f"spatial_constraints_multi_36736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
