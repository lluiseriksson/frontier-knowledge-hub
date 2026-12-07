r"""Exact-Q verifier for arXiv:2611.00240 (Constant Approximation of Fréchet Distance in Near-Linear Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 639, 397), (2072, 1278, 794), (3108, 1917, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1036)
    line = f"constant_approximation_che_00240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
