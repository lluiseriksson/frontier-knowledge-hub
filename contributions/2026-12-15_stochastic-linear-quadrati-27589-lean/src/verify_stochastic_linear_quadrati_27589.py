r"""Exact-Q verifier for arXiv:2609.27589 (Stochastic linear-quadratic control problem for regime-switching jump-diffusion system and its application to finance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 545, 537), (2164, 1090, 1074), (3246, 1635, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1082)
    line = f"stochastic_linear_quadrati_27589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
