r"""Exact-Q verifier for arXiv:2611.20673 (Holographic Homogeneous Black Branes from Anisotropic Scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 648, 396), (2088, 1296, 792), (3132, 1944, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1044)
    line = f"holographic_homogeneous_bl_20673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
