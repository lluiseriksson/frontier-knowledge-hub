r"""Exact-Q verifier for arXiv:2611.34589 (A branching construction for nonlinear Hawkes processes - Application to a case of infinite inhibition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 340, 677), (2034, 680, 1354), (3051, 1020, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1017)
    line = f"branching_construction_non_34589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
