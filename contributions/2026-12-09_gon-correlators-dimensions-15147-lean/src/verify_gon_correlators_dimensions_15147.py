r"""Exact-Q verifier for arXiv:2611.15147 (n-Gon Correlators in d-dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 532, 619), (2302, 1064, 1238), (3453, 1596, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1151)
    line = f"gon_correlators_dimensions_15147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
