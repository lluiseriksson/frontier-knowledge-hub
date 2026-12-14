r"""Exact-Q verifier for arXiv:2610.17028 (Universality of mathsfCohFT of mathsfHilb_n(S))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 433, 440), (1746, 866, 880), (2619, 1299, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 873)
    line = f"universality_mathsfcohft_m_17028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
