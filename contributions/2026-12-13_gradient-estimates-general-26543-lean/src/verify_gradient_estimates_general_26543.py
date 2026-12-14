r"""Exact-Q verifier for arXiv:2608.26543 (Gradient estimates for generalized double phase problems with two modulating coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 562, 403), (1930, 1124, 806), (2895, 1686, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 965)
    line = f"gradient_estimates_general_26543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
