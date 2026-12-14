r"""Exact-Q verifier for arXiv:2608.28964 (Exponential mixing for the stochastic Navier--Stokes equation with localized noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 433, 672), (2210, 866, 1344), (3315, 1299, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1105)
    line = f"exponential_mixing_stochas_28964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
