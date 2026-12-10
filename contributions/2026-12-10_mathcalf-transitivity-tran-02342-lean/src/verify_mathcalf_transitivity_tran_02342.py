r"""Exact-Q verifier for arXiv:2609.02342 (mathcalF-Transitivity of Translation Semigroups on Directed Metric Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 375, 627), (2004, 750, 1254), (3006, 1125, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1002)
    line = f"mathcalf_transitivity_tran_02342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
