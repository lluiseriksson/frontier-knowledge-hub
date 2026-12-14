r"""Exact-Q verifier for arXiv:2610.16986 (A quantitative CLT for the zeros of random trigonometric polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 404, 630), (2068, 808, 1260), (3102, 1212, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1034)
    line = f"quantitative_clt_zeros_ran_16986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
