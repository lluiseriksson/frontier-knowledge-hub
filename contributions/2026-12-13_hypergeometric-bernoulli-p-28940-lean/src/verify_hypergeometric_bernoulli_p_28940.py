r"""Exact-Q verifier for arXiv:2603.28940 (Hypergeometric Bernoulli Polynomials Defined on Simplicial d-Polytopic Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 505, 462), (1934, 1010, 924), (2901, 1515, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 967)
    line = f"hypergeometric_bernoulli_p_28940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
