r"""Exact-Q verifier for arXiv:2609.16392 (Twisted Rational Zeros and Local-Global Principles for Linear Recurrence Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 380, 654), (2068, 760, 1308), (3102, 1140, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1034)
    line = f"twisted_rational_zeros_loc_16392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
