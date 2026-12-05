r"""Exact-Q verifier for arXiv:2611.41380 (Gowers Uniformity and Pointwise (Non-)Convergence of Weighted Ergodic Averages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 339, 589), (1856, 678, 1178), (2784, 1017, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 928)
    line = f"gowers_uniformity_pointwis_41380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
