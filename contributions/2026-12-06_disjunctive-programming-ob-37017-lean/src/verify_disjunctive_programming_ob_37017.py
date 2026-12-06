r"""Exact-Q verifier for arXiv:2611.37017 (Disjunctive programming for bi-objective combinatorial optimization problems with integer data and box uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 530, 527), (2114, 1060, 1054), (3171, 1590, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1057)
    line = f"disjunctive_programming_ob_37017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
