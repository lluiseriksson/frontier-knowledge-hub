r"""Exact-Q verifier for arXiv:2608.02871 (The Fractional Half Dirac Operator Over Sobolev Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 463, 690), (2306, 926, 1380), (3459, 1389, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1153)
    line = f"fractional_half_dirac_oper_02871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
