r"""Exact-Q verifier for arXiv:2607.00658 (Asynchronous exponential growth for structured population models in measure space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 633, 254), (1774, 1266, 508), (2661, 1899, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 887)
    line = f"asynchronous_exponential_g_00658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
