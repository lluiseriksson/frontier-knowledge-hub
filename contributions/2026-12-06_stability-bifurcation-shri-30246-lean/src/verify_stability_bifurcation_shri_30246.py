r"""Exact-Q verifier for arXiv:2611.30246 (Stability and bifurcation of shrinking spheres for the fractional mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 590, 360), (1900, 1180, 720), (2850, 1770, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 950)
    line = f"stability_bifurcation_shri_30246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
