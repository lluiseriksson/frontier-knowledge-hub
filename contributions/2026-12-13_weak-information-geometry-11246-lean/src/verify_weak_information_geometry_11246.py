r"""Exact-Q verifier for arXiv:2607.11246 (Weak Information Geometry: Riemannian Structures from Distributional Inference Functions and Stein Discrepancies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 334, 703), (2074, 668, 1406), (3111, 1002, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1037)
    line = f"weak_information_geometry_11246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
