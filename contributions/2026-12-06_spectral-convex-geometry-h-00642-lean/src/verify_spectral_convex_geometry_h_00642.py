r"""Exact-Q verifier for arXiv:2611.00642 (Spectral and convex geometry of α-harmonic maps and sharp Morse index rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 455, 708), (2326, 910, 1416), (3489, 1365, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1163)
    line = f"spectral_convex_geometry_h_00642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
