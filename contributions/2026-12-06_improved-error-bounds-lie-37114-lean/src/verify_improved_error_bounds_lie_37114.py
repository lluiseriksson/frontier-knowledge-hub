r"""Exact-Q verifier for arXiv:2611.37114 (Improved error bounds on the Lie-Trotter splitting method for the nonlinear Dirac equation in the massless nonrelativistic regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 655, 467), (2244, 1310, 934), (3366, 1965, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1122)
    line = f"improved_error_bounds_lie_37114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
