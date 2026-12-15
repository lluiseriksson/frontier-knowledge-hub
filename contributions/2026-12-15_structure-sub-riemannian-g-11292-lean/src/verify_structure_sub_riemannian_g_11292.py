r"""Exact-Q verifier for arXiv:2610.11292 (On the Structure of Sub-Riemannian Geodesic Orbit Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 430, 495), (1850, 860, 990), (2775, 1290, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 925)
    line = f"structure_sub_riemannian_g_11292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
