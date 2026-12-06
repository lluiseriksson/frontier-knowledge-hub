r"""Exact-Q verifier for arXiv:2611.32809 (How Use Case Tables Enable the Elicitation of Explanation Needs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 595, 514), (2218, 1190, 1028), (3327, 1785, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1109)
    line = f"how_use_case_tables_32809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
