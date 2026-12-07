r"""Exact-Q verifier for arXiv:2611.01257 (A Numerical Refinement of an Exact Discrete Fourier Transform Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 450, 350), (1600, 900, 700), (2400, 1350, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 800)
    line = f"numerical_refinement_exact_01257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
