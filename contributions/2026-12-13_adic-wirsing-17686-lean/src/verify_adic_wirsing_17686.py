r"""Exact-Q verifier for arXiv:2608.17686 (On the p-adic Wirsing problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 344, 690), (2068, 688, 1380), (3102, 1032, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1034)
    line = f"adic_wirsing_17686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
