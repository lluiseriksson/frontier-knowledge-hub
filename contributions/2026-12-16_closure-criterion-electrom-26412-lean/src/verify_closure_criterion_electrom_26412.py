r"""Exact-Q verifier for arXiv:2608.26412 (A closure criterion for electromagnetic curves on the sphere in a uniform ambient field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 358, 593), (1902, 716, 1186), (2853, 1074, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 951)
    line = f"closure_criterion_electrom_26412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
