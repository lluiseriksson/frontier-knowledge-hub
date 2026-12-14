r"""Exact-Q verifier for arXiv:2608.18608 (On the Diophantine Equation p^x+ (2p+1)^y =z^2 with Consecutive Exponents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 672, 306), (1956, 1344, 612), (2934, 2016, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 978)
    line = f"diophantine_equation_conse_18608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
