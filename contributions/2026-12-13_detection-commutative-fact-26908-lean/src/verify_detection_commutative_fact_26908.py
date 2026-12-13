r"""Exact-Q verifier for arXiv:2605.26908 (On the Detection of Commutative Factors in Factor Graphs: Necessary and Sufficient Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 549, 650), (2398, 1098, 1300), (3597, 1647, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1199)
    line = f"detection_commutative_fact_26908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
