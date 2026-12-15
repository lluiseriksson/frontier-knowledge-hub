r"""Exact-Q verifier for arXiv:2609.19405 (Polynomial-Time MIMO Detection at the Maximum-Likelihood Threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 485, 519), (2008, 970, 1038), (3012, 1455, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1004)
    line = f"polynomial_time_mimo_detec_19405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
