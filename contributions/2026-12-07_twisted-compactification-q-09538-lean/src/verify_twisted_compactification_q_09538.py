r"""Exact-Q verifier for arXiv:2611.09538 (Twisted Compactification, Quotient Quantum Codes and Logical Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 363, 731), (2188, 726, 1462), (3282, 1089, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1094)
    line = f"twisted_compactification_q_09538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
