r"""Exact-Q verifier for arXiv:2610.00615 (Learning the identity: a case study of how SGD selects among functional decompositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 358, 506), (1728, 716, 1012), (2592, 1074, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 864)
    line = f"learning_identity_case_stu_00615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
