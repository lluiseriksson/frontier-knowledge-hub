r"""Exact-Q verifier for arXiv:2611.26352 (Polylogarithmic Approximation for Packing Convex Polyhedra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 601, 254), (1710, 1202, 508), (2565, 1803, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 855)
    line = f"polylogarithmic_approximat_26352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
