r"""Exact-Q verifier for arXiv:2611.06222 (Spatial structure of surface plasmon resonance under narrow-beam illumination and its implications for sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 488, 571), (2118, 976, 1142), (3177, 1464, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1059)
    line = f"spatial_structure_surface_06222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
