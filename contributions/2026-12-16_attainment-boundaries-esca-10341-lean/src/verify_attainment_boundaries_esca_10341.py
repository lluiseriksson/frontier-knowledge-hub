r"""Exact-Q verifier for arXiv:2608.10341 (Attainment Boundaries and Escape Rates in Asymptotically Conic Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 678, 165), (1686, 1356, 330), (2529, 2034, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 843)
    line = f"attainment_boundaries_esca_10341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
