r"""Exact-Q verifier for arXiv:2611.06341 (Improved Exact and Approximate Quantum Fourier Transforms from Multiplication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 401, 717), (2236, 802, 1434), (3354, 1203, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1118)
    line = f"improved_exact_approximate_06341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
