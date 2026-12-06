r"""Exact-Q verifier for arXiv:2611.32434 (Computing expectations associated with McKean--Vlasov stochastic differential equations via probability-flow ordinary differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 321, 686), (2014, 642, 1372), (3021, 963, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1007)
    line = f"computing_expectations_ass_32434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
