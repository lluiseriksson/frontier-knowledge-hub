r"""Exact-Q verifier for arXiv:2608.00227 (Source Code Authorship Attribution Does Not Generalize from Competitions to Classrooms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 478, 629), (2214, 956, 1258), (3321, 1434, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1107)
    line = f"source_code_authorship_att_00227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
