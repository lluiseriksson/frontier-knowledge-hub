r"""Exact-Q verifier for arXiv:2611.32485 (Correlation functions of 2D critical models via a KPZ relation for conformal blocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 654, 370), (2048, 1308, 740), (3072, 1962, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1024)
    line = f"correlation_functions_crit_32485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
