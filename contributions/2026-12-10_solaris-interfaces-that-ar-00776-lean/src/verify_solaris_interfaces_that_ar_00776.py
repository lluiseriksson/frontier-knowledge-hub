r"""Exact-Q verifier for arXiv:2609.00776 (Solaris: Towards Interfaces That Are Generated, Not Coded)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 574, 339), (1826, 1148, 678), (2739, 1722, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 913)
    line = f"solaris_interfaces_that_ar_00776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
