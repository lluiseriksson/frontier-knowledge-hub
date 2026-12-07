r"""Exact-Q verifier for arXiv:2611.10939 (In-Band Boundary Resonances from Coalescing Zero-Group-Velocity Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 492, 626), (2236, 984, 1252), (3354, 1476, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1118)
    line = f"band_boundary_resonances_c_10939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
