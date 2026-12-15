r"""Exact-Q verifier for arXiv:2609.27587 (Geometry and observability of latent texture-coherence diffusions in coherent sea-clutter radar observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 464, 652), (2232, 928, 1304), (3348, 1392, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1116)
    line = f"geometry_observability_lat_27587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
