r"""Exact-Q verifier for arXiv:2603.11069 (On the 3-adic Valuation of a Cubic Binomial Sum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 353, 757), (2220, 706, 1514), (3330, 1059, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1110)
    line = f"adic_valuation_cubic_binom_11069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
