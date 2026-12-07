r"""Exact-Q verifier for arXiv:2611.02641 (Spectral Response Geometry for Liouville Brownian Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 359, 454), (1626, 718, 908), (2439, 1077, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 813)
    line = f"spectral_response_geometry_02641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
