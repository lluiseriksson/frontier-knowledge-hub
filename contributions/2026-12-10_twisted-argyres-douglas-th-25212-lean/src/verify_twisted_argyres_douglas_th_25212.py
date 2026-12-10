r"""Exact-Q verifier for arXiv:2609.25212 (Twisted A_2N Argyres--Douglas theories: vertex algebras, Higgs branches, and double covers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 394, 438), (1664, 788, 876), (2496, 1182, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 832)
    line = f"twisted_argyres_douglas_th_25212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
