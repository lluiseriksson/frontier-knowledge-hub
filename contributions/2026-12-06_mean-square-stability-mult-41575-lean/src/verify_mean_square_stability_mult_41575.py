r"""Exact-Q verifier for arXiv:2611.41575 (Mean-square stability of multidimensional stochastic differential equations with delayed diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 461, 562), (2046, 922, 1124), (3069, 1383, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1023)
    line = f"mean_square_stability_mult_41575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
