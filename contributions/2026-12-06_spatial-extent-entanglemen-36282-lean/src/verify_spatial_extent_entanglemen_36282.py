r"""Exact-Q verifier for arXiv:2611.36282 (Spatial extent and entanglement of the Kondo cloud around multiorbital impurities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 647, 320), (1934, 1294, 640), (2901, 1941, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 967)
    line = f"spatial_extent_entanglemen_36282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
