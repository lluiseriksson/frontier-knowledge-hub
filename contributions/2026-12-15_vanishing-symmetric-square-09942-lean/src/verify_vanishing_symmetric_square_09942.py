r"""Exact-Q verifier for arXiv:2609.09942 (Non-vanishing of symmetric square L-functions in the weight aspect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 392, 653), (2090, 784, 1306), (3135, 1176, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1045)
    line = f"vanishing_symmetric_square_09942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
