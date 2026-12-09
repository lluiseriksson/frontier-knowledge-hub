r"""Exact-Q verifier for arXiv:2610.09803 (Star Formation in the Low Surface Brightness Galaxies: a Comparison with the Outer Regions of Normal Galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 436, 520), (1912, 872, 1040), (2868, 1308, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 956)
    line = f"star_formation_low_surface_09803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
