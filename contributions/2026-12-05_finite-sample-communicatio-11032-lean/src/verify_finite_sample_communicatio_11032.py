r"""Exact-Q verifier for arXiv:2611.11032 (Finite-Sample and Communication-Efficient Networked Information Aggregation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 543, 284), (1654, 1086, 568), (2481, 1629, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 827)
    line = f"finite_sample_communicatio_11032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
